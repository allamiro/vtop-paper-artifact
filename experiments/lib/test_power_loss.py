"""Tests for vtoplab.power_loss_truncate with a WAL that SQLite has partly checkpointed.

  research/.venv/bin/python research/experiments/lib/test_power_loss.py

Each case builds a small ledger in WAL mode with the engine's shape (a `batches` table with batch_id and state),
writes a history of commits, and copies vtop.db, -wal and -shm while the connections are still open (the files a
SIGKILL leaves behind). Auto-checkpoints are off; the checkpoint is run by hand while a reader holds an older
snapshot, so it copies only part of the WAL (nBackfill < mxFrame), as in the 8f9bc20e smoke (1002 of 1010 frames).

The pre-fix harness cut at the last fsynced (VERIFIED/SOURCE_COMMITTED) commit even when it lay below the
checkpointed frames; on top of the newer main file that gives a mixed image ("malformed", or rows from after the
cut). The fixed one must never cut below the checkpoint and must leave an image that opens cleanly.
"""
from __future__ import annotations

import json
import shutil
import sqlite3
import sys
import tempfile
import types
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vtoplab as v  # noqa: E402

PAD = b"x" * 1500  # about two rows per 4 KiB page, so rows far apart live on different pages
FSZ = 24 + 4096


def _commit(con, sql, *args):
    con.execute("BEGIN")
    con.execute(sql, args)
    con.execute("COMMIT")


def _ledger(d: Path, rows: int = 200):
    """A fully checkpointed ledger of `rows` batches in BATCHING, then an empty WAL (all later frames are new)."""
    db = d / "vtop.db"
    w = sqlite3.connect(db, isolation_level=None)
    w.execute("PRAGMA journal_mode=WAL")
    w.execute("PRAGMA wal_autocheckpoint=0")
    w.execute("CREATE TABLE batches (batch_id TEXT PRIMARY KEY, state TEXT NOT NULL, pad BLOB)")
    w.execute("CREATE INDEX batches_state ON batches(state)")
    w.execute("BEGIN")
    for i in range(rows):
        w.execute("INSERT INTO batches VALUES (?, 'batching', ?)", (f"b{i:03d}", PAD))
    w.execute("COMMIT")
    w.execute("PRAGMA wal_checkpoint(TRUNCATE)")
    return db, w


def _crash_copy(db: Path, dst: Path) -> types.SimpleNamespace:
    """Copy db, -wal and -shm as a SIGKILL would leave them (connections still open, writer idle)."""
    (dst / "state").mkdir(parents=True)
    for suf in ("", "-wal", "-shm"):
        shutil.copyfile(f"{db}{suf}", dst / "state" / f"vtop.db{suf}")
    return types.SimpleNamespace(db=dst / "state" / "vtop.db", raw=dst, n_starts=1)


def _states(db: Path) -> dict:
    con = sqlite3.connect(db)
    try:
        assert con.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
        return dict(con.execute("SELECT batch_id, state FROM batches"))
    finally:
        con.close()


def _note(run) -> dict:
    return json.loads((Path(run.raw) / "power-cuts.jsonl").read_text().splitlines()[-1])


def _wal_size(db: Path) -> int:
    return Path(f"{db}-wal").stat().st_size


def _partial_checkpoint_history(d: Path, full_after_checkpoint: bool):
    """VERIFIED commit, NORMAL commits, a reader at snapshot R, more NORMAL commits, a checkpoint that copies
    only up to R, more NORMAL commits (and optionally one VERIFIED commit among them)."""
    db, w = _ledger(d)
    _commit(w, "UPDATE batches SET state='verified' WHERE batch_id='b000'")  # fsynced in the engine
    legacy_cut = _wal_size(db)  # the pre-fix harness's cut: the last fsynced commit
    at_legacy = dict(w.execute("SELECT batch_id, state FROM batches"))
    for i in range(150, 170):  # NORMAL writes on pages the fsynced commit did not touch
        _commit(w, "UPDATE batches SET state='sealed' WHERE batch_id=?", f"b{i:03d}")
    r = sqlite3.connect(db, isolation_level=None)
    r.execute("BEGIN")
    at_floor = dict(r.execute("SELECT batch_id, state FROM batches"))  # holds read mark R
    for i in range(170, 190):
        _commit(w, "UPDATE batches SET state='sealed' WHERE batch_id=?", f"b{i:03d}")
    busy, log, ckpt = w.execute("PRAGMA wal_checkpoint(PASSIVE)").fetchone()
    assert busy == 0 and 0 < ckpt < log, (busy, log, ckpt)  # partial: the reader keeps frames > R out
    full_cut = None
    for i in range(190, 200):
        _commit(w, "UPDATE batches SET state='sealed' WHERE batch_id=?", f"b{i:03d}")
        if full_after_checkpoint and i == 194:
            _commit(w, "UPDATE batches SET state='source_committed' WHERE batch_id='b000'")
            full_cut = _wal_size(db)
            at_full = dict(w.execute("SELECT batch_id, state FROM batches"))
    run = _crash_copy(db, d / "crash")
    r.execute("COMMIT")
    r.close()
    w.close()
    return run, dict(legacy_cut=legacy_cut, at_legacy=at_legacy, at_floor=at_floor, ckpt=ckpt, log=log,
                     full_cut=full_cut, at_full=at_full if full_after_checkpoint else None)


def test_partial_checkpoint_cut_never_below_it():
    with tempfile.TemporaryDirectory() as td:
        d = Path(td)
        run, h = _partial_checkpoint_history(d, full_after_checkpoint=False)
        floor_bytes = 32 + h["ckpt"] * FSZ
        assert h["legacy_cut"] < floor_bytes  # the scenario exercises the bug

        # What the pre-fix harness produced: the WAL prefix up to the last fsynced commit on top of the newer
        # main file. Unreadable, or not the ledger at that commit (rows written after it leak in).
        legacy = d / "legacy"
        legacy.mkdir()
        mixed = v._states_at(run.db, Path(f"{run.db}-wal").read_bytes(), h["legacy_cut"], legacy)
        assert mixed is None or mixed != h["at_legacy"], "expected a mixed image below the checkpoint"

        out = v.power_loss_truncate(run)
        note = _note(run)
        assert set(out) == {"wal_bytes", "kept_bytes", "commits", "dropped_commits"}  # trial record unchanged
        ck = note["checkpoint"]
        assert ck["source"] == "shm" and ck["n_backfill"] == h["ckpt"], ck
        assert note["floor_frame"] >= h["ckpt"]
        assert out["kept_bytes"] >= floor_bytes, (out, floor_bytes)
        assert (out["kept_bytes"] - 32) % FSZ == 0
        assert out["dropped_commits"] > 0 and note["decision"] == "checkpoint-floor" and note["cut_raised_to_floor"]
        assert note["image"] == "ok" and note["unreadable_prefixes"] == 0
        assert Path(run.db).stat().st_size > 0 and not Path(f"{run.db}-shm").exists()
        assert _states(run.db) == h["at_floor"]  # opens cleanly, at exactly the checkpointed snapshot


def test_fsynced_commit_above_checkpoint_is_the_cut():
    with tempfile.TemporaryDirectory() as td:
        run, h = _partial_checkpoint_history(Path(td), full_after_checkpoint=True)
        out = v.power_loss_truncate(run)
        note = _note(run)
        assert out["kept_bytes"] == h["full_cut"] > 32 + h["ckpt"] * FSZ
        assert note["decision"] == "last-fsynced-commit" and not note["cut_raised_to_floor"]
        assert out["dropped_commits"] == 5
        assert _states(run.db) == h["at_full"]


def test_no_checkpoint_behaves_as_before():
    with tempfile.TemporaryDirectory() as td:
        d = Path(td)
        db, w = _ledger(d)
        _commit(w, "UPDATE batches SET state='batching' WHERE batch_id='b001'")
        _commit(w, "UPDATE batches SET state='verified' WHERE batch_id='b000'")
        cut = _wal_size(db)
        at_cut = dict(w.execute("SELECT batch_id, state FROM batches"))
        for i in range(150, 160):
            _commit(w, "UPDATE batches SET state='sealed' WHERE batch_id=?", f"b{i:03d}")
        run = _crash_copy(db, d / "crash")
        w.close()
        out = v.power_loss_truncate(run)
        note = _note(run)
        assert note["checkpoint"]["n_backfill"] == 0 and note["floor_frame"] == 0
        assert out["kept_bytes"] == cut and out["dropped_commits"] == 10 and note["decision"] == "last-fsynced-commit"
        assert _states(run.db) == at_cut


def test_unreadable_wal_index_keeps_the_whole_wal():
    with tempfile.TemporaryDirectory() as td:
        run, _h = _partial_checkpoint_history(Path(td), full_after_checkpoint=False)
        Path(f"{run.db}-shm").unlink()
        size = _wal_size(run.db)
        out = v.power_loss_truncate(run)
        note = _note(run)
        assert out["kept_bytes"] == size and out["dropped_commits"] == 0
        assert note["decision"] == "no-cut:no-shm" and note["image"] == "ok"
        _states(run.db)


def test_states_at_handles_database_errors():
    with tempfile.TemporaryDirectory() as td:
        d = Path(td)
        bad = d / "bad.db"
        bad.write_bytes(b"not a database" * 512)
        work = d / "w"
        work.mkdir()
        assert v._states_at(bad, b"", 0, work) is None  # DatabaseError, not OperationalError
        empty = d / "empty.db"
        sqlite3.connect(empty).close()
        assert v._states_at(empty, b"", 0, work) == {}  # no batches table yet


if __name__ == "__main__":
    tests = [f for n, f in sorted(globals().items()) if n.startswith("test_") and callable(f)]
    for f in tests:
        f()
        print(f"ok  {f.__name__}")
    print(f"{len(tests)} passed")
