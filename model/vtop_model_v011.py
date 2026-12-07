#!/usr/bin/env python3
"""Bounded model of VTOP v0.11.0's pipelined archive path (E-RQ1-M, decision D18, gate G3).

A separate file so that vtop_model.py (v060/v070/v010) and its results stay exactly as they are; it imports
that file's storage and commit helpers (stable object keys, verification, the I1/I2 commit check).

What v0.11.0 changes (pipelining, vtop-engine #892/#895). Read at main 367fac2 (no #924) and at PR #924's head
11c13af (8f9bc20 + main); line numbers "main / PR":
  * run_cycle hands every sealed window to a task of its own and does NOT wait for it: reading goes on while
    batches are on the wire, across cycles (run_cycle :4235 / :4345). Each task waits for one of `width` upload
    slots (acquire_upload_slot :4664 / :4824).
  * The in-flight bound is per SOURCE TYPE, not per unit: reading pauses while the type's unsettled windows hold
    width x max_bytes bytes or 2 x width batches (inflight_is_full :4754 / :4915). The model has one unit and
    takes W = the most windows of that unit unsettled at once. That is the bounded-check parameter, not a model
    of the engine's budget: W = k covers every engine execution in which at most k windows of the unit are
    unsettled at once, whatever `width` is (the engine allows up to 2 x width for one unit, fewer when other
    units of the type hold part of the budget). Upload slots are not modelled apart from W, so any in-flight
    task may take the next step. Other units of the type only delay this unit's commits (the queue front is
    per type: head-of-line blocking); the model never forces a settlement or a task step, so those delays are
    among its schedules. Superseding, rewinds and commits act per unit, as here.
  * settle_inflight (:4877 / :5038) acts on the per-source-type queue in seal order: it joins the tasks that
    have finished (one snapshot), hands back every failure in the queue (later windows of the same unit are
    marked superseded; a superseded failure rewinds nothing; one rewind per unit, to the lowest start,
    lowest_rewind_per_unit :7295 / :7456), commits from the FRONT only (:5122 PR; a VERIFIED window waits for
    every earlier one to settle; a superseded VERIFIED one is held, Unsettled::held_in_process :7230 / :7391),
    then applies the rewind (adapter read position := max(start, committed), file_source.rs:4179).
  * A held row, or one whose source commit failed, is settled by a later pass (settle_verified :4193 PR,
    held_row_may_settle :7427 PR), as in v0.10.x.
  * Recovery (recover :5492 / :5653) is the v0.10.x recovery: lowest uncommitted start per unit, rewind to
    max(start, committed), VERIFIED rows re-checked and held above the rewind, rows committed past retired
    (SUPERSEDED, #567).
  * Ledger durability (vtop-state sqlite_store.rs:486-495): WAL; VERIFIED and SOURCE_COMMITTED are written at
    synchronous=FULL, which syncs every earlier WAL frame; every other write is NORMAL. A power loss drops a
    TAIL of the writes after the last FULL one (WAL is a prefix log); a kill (SIGKILL) drops nothing.

Where the BATCHING row is written (the #924 question), --rows:
  * seal  (PR #924, Pipeline::record_queued :907 at 11c13af): each window's row is written when it is queued,
    in seal order, before its task starts and before the next window is read; each row is its own step, so
    crashes fall between them.
  * task  (main 08e072a0 .. 367fac2, process_until_verified :1004): the task writes its own row as its first
    action, after it wins an upload slot, so rows are written in task order, not seal order.
  PR #924 at 260401d2/bf53efb rebuilt the batch id in the task, so its updates missed the queued row and nothing
  committed; 8f9bc20 hands the task the queued row's batch id (:1067). The model has always used one id per
  attempt, i.e. the 8f9bc20 behaviour.

Extra faults (each bounded, default 0):
  --insert-fails K  the queued row's insert is refused (record_queued returns Err). Up to bf53efb the PR kept
                    recording later windows of the pass (`continue`). --insert-fix is 8f9bc20's rule
                    (`unrecorded_units` :4758 at 11c13af): later windows of that unit in the pass are not
                    recorded or started; they get an Err result and are handed back with the failed one. The
                    model applies it until the failure settles, which in the engine is the end of the same
                    pass (the Err result is set at once and settle_inflight ends run_cycle).
  --refusals K      the source refuses a hand-back (replayability assumption), as in vtop_model.py.
  --loss-any        a power loss may drop ANY unsynced writes (per row a tail), not only a WAL tail: an
                    assumption ablation for "a durable later row implies durable earlier rows".

Rule ablations (variants): v011-nohandback (failures not handed back in the running path), v011-noorder
(any VERIFIED, not superseded window may commit, in any order; recovery commits in any order),
v011-nosupersede (later windows of a failed unit are not superseded, so they commit from the front).

Checked: I1 and I2 exactly as vtop_model.py (adapter_commit), I5 in terminal states, D1/D2 counted. New:
  I7 row contiguity (counted on every state the engine is down in, i.e. the ledger recovery reads): every
     range between the committed point C and the highest range that has a ledger row has a ledger row.
     It is the paper-level statement of #924's invariant; a hole is the precondition of the 08e072a0 bug.

Usage:
  vtop_model_v011.py --rows seal --ranges 3 --width 2 --fails 1 --crashes 1 --ledger-loss 1
  vtop_model_v011.py --sweep --out results.json
"""
from __future__ import annotations

import argparse
import itertools
import json
import os
import sys
import time
from collections import deque
from dataclasses import dataclass, replace
from typing import Iterator, Optional

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vtop_model import (  # noqa: E402  (shared helpers; vtop_model.py is not modified)
    COMMITTED, FAILED, MAN, OBJ, PRE_VERIFIED, SEALED, SUPERSEDED, VER, Violation,
    adapter_commit, ever_verified, evidenced, lget, obj_intact_verified, keyof, sput010, sverify,
)

VARIANTS = ("v011", "v011-nohandback", "v011-noorder", "v011-nosupersede")
FULL_SYNC = (VER, COMMITTED)


@dataclass(frozen=True)
class Params:
    variant: str
    rows: str          # "seal" (#924) or "task" (08e072a0)
    ranges: int
    width: int
    fails: int
    crashes: int
    ledger_loss: int
    mutations: int
    refusals: int = 0
    insert_fails: int = 0
    insert_fix: bool = False
    loss_any: bool = False


# queue entry: (aid, r, recorded, res, superseded, handled, err)
#   recorded  the ledger row was written (by the queue step or the task)
#   res       None until a settlement joins the finished task: "V" (VERIFIED) or "F" (failed before VERIFIED)
#   err       the row insert was refused (no row, no task): a pre-VERIFIED failure
@dataclass(frozen=True)
class State:
    up: bool
    H: int                         # adapter read head
    C: int                         # committed progress (durable at the source)
    ledger: tuple                  # ((aid, r, state), ...)
    storage: tuple                 # ((key, r, intact, verified), ...)
    queue: tuple = ()              # in-flight windows in seal order
    settle: Optional[tuple] = None  # (rewinds,) while a settlement's commit loop runs
    recq: Optional[tuple] = None   # recovery commit queue
    rec_pending: Optional[int] = None  # adapter commit done, ledger COMMITTED not yet written
    unsynced: tuple = ()           # ((aid, prev_state or None), ...) NORMAL writes since the last FULL sync
    fails: int = 0
    crashes: int = 0
    losses: int = 0
    muts: int = 0
    next_aid: int = 0
    unrepairable: int = 0
    damaged_commits: int = 0
    unsettled: tuple = ()          # ((aid, held, committed_at_hold), ...)
    objkey: tuple = ()
    refusals: int = 0
    ifails: int = 0


# ---------------------------------------------------------------- ledger with WAL durability

def lset(s: State, aid: int, new: str, r: Optional[int] = None) -> State:
    prev, rows, found = None, [], False
    for a, rr, st in s.ledger:
        if a == aid:
            prev, found = st, True
            rows.append((a, rr, new))
        else:
            rows.append((a, rr, st))
    if not found:
        rows.append((aid, r, new))
        rows.sort()
    unsynced = () if new in FULL_SYNC else s.unsynced + ((aid, prev),)
    return replace(s, ledger=tuple(rows), unsynced=unsynced)


def undo(ledger: tuple, lost: list) -> tuple:
    """Roll back the lost writes; `lost` in write order. Per row, its earliest lost write's prior state wins."""
    first: dict = {}
    for aid, prev in lost:
        first.setdefault(aid, prev)
    out = []
    for a, r, st in ledger:
        if a in first:
            if first[a] is not None:
                out.append((a, r, first[a]))
        else:
            out.append((a, r, st))
    return tuple(out)


def loss_choices(unsynced: tuple, loss_any: bool) -> Iterator[tuple[str, list]]:
    n = len(unsynced)
    if not loss_any:  # WAL: a tail of 1..n writes
        for k in range(1, n + 1):
            yield f"tail{k}", list(unsynced[n - k:])
        return
    # per row a tail of its own writes, rows independent (not a WAL)
    by_row: dict = {}
    for i, (aid, _) in enumerate(unsynced):
        by_row.setdefault(aid, []).append(i)
    aids = sorted(by_row)
    for ks in itertools.product(*[range(len(by_row[a]) + 1) for a in aids]):
        if not any(ks):
            continue
        idx = sorted(i for a, k in zip(aids, ks) for i in by_row[a][len(by_row[a]) - k:])
        yield "any" + "".join(f"a{a}x{k}" for a, k in zip(aids, ks) if k), [unsynced[i] for i in idx]


# ---------------------------------------------------------------- queue helpers

def qset(q: tuple, i: int, **kw) -> tuple:
    aid, r, rec, res, sup, handled, err = q[i]
    d = dict(aid=aid, r=r, rec=rec, res=res, sup=sup, handled=handled, err=err)
    d.update(kw)
    return q[:i] + ((d["aid"], d["r"], d["rec"], d["res"], d["sup"], d["handled"], d["err"]),) + q[i + 1:]


def finished(s: State, e: tuple) -> Optional[str]:
    aid, r, rec, res, sup, handled, err = e
    if err:
        return "F"
    if not rec:
        return None
    st = lget(s, aid)[1]
    return "V" if st == VER else "F" if st == FAILED else None


def holes(s: State) -> Optional[int]:
    """I7: the lowest range in [C, highest range with a row) that has no ledger row, else None."""
    rs = {r for _, r, _ in s.ledger}
    top = max((r for r in rs if r >= s.C), default=None)
    if top is None:
        return None
    for q in range(s.C, top):
        if q not in rs:
            return q
    return None


# ---------------------------------------------------------------- transitions

def successors(s: State, p: Params) -> Iterator[tuple[str, State]]:
    if not s.up:
        yield from recover(s, p)
        if s.muts < p.mutations:  # storage damages the object of a VERIFIED row while the engine is down
            for a, r, st in s.ledger:
                if st == VER and obj_intact_verified(s, a):
                    k = keyof(s, a)
                    rows = tuple((aa, rr, False if aa == k else i, v) for aa, rr, i, v in s.storage)
                    yield f"corrupt(aid{a})", replace(s, storage=rows, muts=s.muts + 1)
        return

    if s.crashes < p.crashes:
        crashed = replace(s, up=False, queue=(), settle=None, recq=None, rec_pending=None, unsettled=(),
                          crashes=s.crashes + 1)
        yield "crash(kill)", crashed  # nothing lost; unsynced writes stay unsynced
        if s.losses < p.ledger_loss and s.unsynced:
            for tag, lost in loss_choices(s.unsynced, p.loss_any):
                yield (f"crash+power_loss({tag})",
                       replace(crashed, ledger=undo(crashed.ledger, lost), unsynced=(), losses=s.losses + 1))

    if s.rec_pending is not None:
        yield f"ledger_commit(aid{s.rec_pending})", replace(lset(s, s.rec_pending, COMMITTED), rec_pending=None)
        return
    if s.recq:
        aid, rest = s.recq[0], s.recq[1:]
        r, _ = lget(s, aid)
        ns = adapter_commit(s, r, aid, mono=True)
        yield f"rec_adapter_commit(aid{aid},r{r})", replace(ns, recq=rest or None, rec_pending=aid)
        if s.fails < p.fails:
            yield (f"rec_adapter_commit_fail(aid{aid})",
                   replace(s, recq=rest or None, fails=s.fails + 1,
                           unsettled=tuple(sorted(s.unsettled + ((aid, False, -1),)))))
        return
    if s.recq is not None:
        s = replace(s, recq=None)

    # Tasks run concurrently with everything below (but not between an adapter commit and its ledger write).
    yield from task_steps(s, p)

    if s.settle is not None:
        yield from settle_commit_loop(s, p)
        return

    # A later pass settles held rows and rows whose source commit failed (settle_verified).
    if s.unsettled:
        yield from settle_unsettled(s, p)

    q = s.queue
    unrecorded = [i for i, e in enumerate(q) if not e[2] and not e[6]]
    if p.rows == "seal" and unrecorded:
        # Pipeline::record_queued: the next queued window's row, in seal order, before its task starts.
        i = unrecorded[0]
        aid, r = q[i][0], q[i][1]
        pending_err = any(e[6] and not e[5] for e in q[:i])
        if p.insert_fix and pending_err:
            yield f"skip_record(aid{aid},r{r})", replace(s, queue=qset(q, i, err=True))
        else:
            yield f"record(aid{aid},r{r})", replace(lset(s, aid, SEALED, r), queue=qset(q, i, rec=True))
            if s.ifails < p.insert_fails:
                yield f"record_refused(aid{aid},r{r})", replace(s, queue=qset(q, i, err=True), ifails=s.ifails + 1)
        return  # the pass records its windows before it reads or settles again

    if s.H < p.ranges and len(q) < p.width:
        aid = s.next_aid
        entry = (aid, s.H, False, None, False, False, False)
        yield f"read_seal(r{s.H})", replace(s, H=s.H + 1, next_aid=aid + 1, queue=q + (entry,))

    yield from settle_begin(s, p)


def task_steps(s: State, p: Params) -> Iterator[tuple[str, State]]:
    for i, e in enumerate(s.queue):
        aid, r, rec, res, sup, handled, err = e
        if err:
            continue
        if not rec:
            if p.rows == "task":  # 08e072a0: the task writes its own row, in whatever order tasks start
                yield f"task_record(aid{aid},r{r})", replace(lset(s, aid, SEALED, r), queue=qset(s.queue, i, rec=True))
            continue
        st = lget(s, aid)[1]
        if st not in PRE_VERIFIED:
            continue
        if st == SEALED:
            yield f"upload_obj(aid{aid})", sput010(lset(s, aid, OBJ), aid, r)
        elif st == OBJ:
            yield f"upload_manifest(aid{aid})", lset(s, aid, MAN)
        elif st == MAN:
            vs = sverify(s, aid)
            if vs is not None:
                yield f"verify(aid{aid})", lset(vs, aid, VER)
        if s.fails < p.fails:
            yield f"fail(aid{aid})", replace(lset(s, aid, FAILED), fails=s.fails + 1)


def settle_begin(s: State, p: Params) -> Iterator[tuple[str, State]]:
    """settle_inflight: join the finished tasks, then hand back failures (supersede later windows)."""
    q = s.queue
    joined = False
    for i, e in enumerate(q):
        if e[3] is None:
            f = finished(s, e)
            if f is not None:
                q = qset(q, i, res=f)
                joined = True
    if not joined and not (q and q[0][3] is not None):
        return
    rewinds = []
    for i in range(len(q)):
        aid, r, rec, res, sup, handled, err = q[i]
        if handled or res != "F":
            continue
        q = qset(q, i, handled=True)
        if sup:
            continue  # the rewind below it covers it
        if p.variant != "v011-nosupersede":
            for j in range(i + 1, len(q)):
                q = qset(q, j, sup=True)
        rewinds.append(r)
    yield "settle_begin", replace(s, queue=q, settle=(tuple(rewinds),))


def settle_commit_loop(s: State, p: Params) -> Iterator[tuple[str, State]]:
    (rewinds,) = s.settle
    q = s.queue
    choices = [0] if q and q[0][3] is not None else []
    if p.variant == "v011-noorder":  # ablation: any VERIFIED, not superseded window, in any order
        choices = sorted(set(choices) | {i for i, e in enumerate(q) if e[3] == "V" and not e[4]})
    for i in choices:
        aid, r, rec, res, sup, handled, err = q[i]
        rest = q[:i] + q[i + 1:]
        if res == "V" and sup:
            uns = tuple(sorted(s.unsettled + ((aid, True, s.C),)))
            yield f"hold(aid{aid},r{r})", replace(s, queue=rest, unsettled=uns)
        elif res == "V":
            ns = adapter_commit(s, r, aid, mono=True)
            yield f"adapter_commit(aid{aid},r{r})", replace(ns, queue=rest, rec_pending=aid)
            if s.fails < p.fails:
                uns = tuple(sorted(s.unsettled + ((aid, False, -1),)))
                yield f"adapter_commit_fail(aid{aid})", replace(s, queue=rest, fails=s.fails + 1, unsettled=uns)
        else:
            yield f"pop_failed(aid{aid},r{r})", replace(s, queue=rest)
    if choices:
        return
    if rewinds and p.variant != "v011-nohandback":
        H = max(min(rewinds), s.C)  # lowest failed start of the unit, clamped at the committed point
        yield f"rewind(r{min(rewinds)})", replace(s, H=H, settle=None)
        if s.refusals < p.refusals:
            yield "replay_refused", replace(s, settle=None, refusals=s.refusals + 1)
    else:
        yield "settle_end", replace(s, settle=None)


def settle_unsettled(s: State, p: Params) -> Iterator[tuple[str, State]]:
    """settle_verified / settle_one / held_row_may_settle."""
    for u in s.unsettled:
        aid, held, at = u
        rest = tuple(x for x in s.unsettled if x != u)
        row = lget(s, aid)
        if row is None or row[1] != VER:
            yield f"settle_drop(aid{aid})", replace(s, unsettled=rest)
            continue
        r = row[0]
        if held:
            if s.C >= r + 1 and s.C > at:
                yield f"settle_held(aid{aid},r{r})", replace(lset(s, aid, COMMITTED), unsettled=rest)
        else:
            ns = adapter_commit(s, r, aid, mono=True)
            yield f"settle_commit(aid{aid},r{r})", replace(ns, unsettled=rest, rec_pending=aid)
            if s.fails < p.fails:
                yield f"settle_commit_fail(aid{aid})", replace(s, fails=s.fails + 1)


def recover(s: State, p: Params) -> Iterator[tuple[str, State]]:
    """recover() (engine.rs :5609 at bf53efb; unchanged from v0.10.x in what is modelled here)."""
    ns = replace(s, up=True, H=s.C, queue=(), settle=None, recq=None, rec_pending=None, unsettled=())
    rewinds, verified = [], []
    for a, r, st in [x for x in ns.ledger if x[2] not in (COMMITTED, SUPERSEDED)]:
        if st == VER:
            if obj_intact_verified(ns, a):
                verified.append((a, r))
                continue
            if r < ns.C:  # D1: detected, but the rewind is clamped
                ns = replace(ns, unrepairable=ns.unrepairable + 1)
            ns = lset(ns, a, FAILED)
            rewinds.append(r)
        elif r < ns.C:  # committed_past (#567)
            ns = lset(ns, a, SUPERSEDED)
        else:
            ns = lset(ns, a, FAILED)
            rewinds.append(r)
    landed = max(min(rewinds), ns.C) if rewinds else None
    queue, held = [], []
    for a, r in sorted(verified, key=lambda x: x[1]):
        if landed is not None and landed < r:  # holds_back
            held.append((a, True, ns.C))
        else:
            queue.append(a)
    H = landed if landed is not None else ns.C
    orders = sorted(set(itertools.permutations(queue))) if p.variant == "v011-noorder" else [tuple(queue)]
    for qq in orders:
        yield f"recover(H:={H})", replace(ns, H=H, recq=qq if qq else None, unsettled=tuple(sorted(held)))


def clamp(s: State) -> State:
    return replace(s, H=max(s.H, s.C)) if s.up and s.recq is None and s.settle is None else s


def normalize(s: State, p: Params) -> State:
    """Merge states that differ only in what cannot matter any more (sound for every checked property):
    - the unsynced-write list once no power loss can happen on this path (losses or crashes used up);
    - attempt ids: renumbered 0..k-1 in increasing order (a monotone map, so every order the model reads -
      ledger order, queue order, recovery's scan - is kept), next_aid = k. Ids only name attempts and their
      per-attempt object keys; stable keys are negative and are not renamed;
    - the D1/D2 path counters, capped at 1 (only "has happened" is reported)."""
    s = clamp(s)
    if s.unsynced and (s.losses >= p.ledger_loss or s.crashes >= p.crashes):
        s = replace(s, unsynced=())
    ids = {a for a, _, _ in s.ledger} | {e[0] for e in s.queue} | {u[0] for u in s.unsettled}
    ids |= {a for a, _ in s.objkey} | {k for a, k in s.objkey if k >= 0} | {a for a, _, _, _ in s.storage if a >= 0}
    ids |= set(s.recq or ()) | {a for a, _ in s.unsynced}
    if s.rec_pending is not None:
        ids.add(s.rec_pending)
    m = {a: i for i, a in enumerate(sorted(ids))}
    if any(a != i for a, i in m.items()) or s.next_aid != len(m):
        f = lambda a: m[a] if a >= 0 else a  # noqa: E731
        s = replace(
            s,
            ledger=tuple((m[a], r, st) for a, r, st in s.ledger),
            storage=tuple(sorted((f(a), r, i, v) for a, r, i, v in s.storage)),
            queue=tuple((m[e[0]],) + e[1:] for e in s.queue),
            unsettled=tuple(sorted((m[a], h, at) for a, h, at in s.unsettled)),
            objkey=tuple(sorted((m[a], f(k)) for a, k in s.objkey)),
            recq=tuple(m[a] for a in s.recq) if s.recq else s.recq,
            rec_pending=m[s.rec_pending] if s.rec_pending is not None else None,
            unsynced=tuple((m[a], prev) for a, prev in s.unsynced),
            next_aid=len(m),
        )
    if s.unrepairable > 1 or s.damaged_commits > 1:
        s = replace(s, unrepairable=min(s.unrepairable, 1), damaged_commits=min(s.damaged_commits, 1))
    return s


# ---------------------------------------------------------------- search

@dataclass
class Result:
    params: dict
    states: int = 0
    transitions: int = 0
    depth: int = 0
    terminal: int = 0
    violation: Optional[dict] = None
    max_duplicates: int = 0
    terminal_with_duplicates: int = 0
    stalled: int = 0
    unrepairable_states: int = 0
    damaged_commit_states: int = 0
    hole_states: int = 0             # I7: down states whose ledger has a hole above C
    hole_example: Optional[list] = None
    deadlocks: int = 0               # up states with no successor that are not terminal (should be 0)
    deadlock_example: Optional[list] = None
    holds: int = 0                   # hold transitions taken (coverage)
    supersedes: int = 0              # settle_begin steps that superseded a window (coverage)
    seconds: float = 0.0


LIMIT = 30_000_000


def check(p: Params, limit: Optional[int] = None) -> Result:
    limit = limit or LIMIT
    t0 = time.time()
    init = State(up=True, H=0, C=0, ledger=(), storage=())
    res = Result(params=p.__dict__.copy())
    parent: dict = {init: (None, "init", 0)}
    dq = deque([init])
    while dq:
        s = dq.popleft()
        res.states += 1
        if res.states > limit:
            raise RuntimeError("state limit reached")
        d = parent[s][2]
        res.depth = max(res.depth, d)
        n = 0
        try:
            for label, ns in successors(s, p):
                ns = normalize(ns, p)
                n += 1
                res.transitions += 1
                if label.startswith("hold("):
                    res.holds += 1
                if label == "settle_begin" and sum(e[4] for e in ns.queue) > sum(e[4] for e in s.queue):
                    res.supersedes += 1
                if ns not in parent:
                    parent[ns] = (s, label, d + 1)
                    dq.append(ns)
        except Violation as v:
            res.violation = {"property": v.prop, "detail": v.detail, "trace": trace(parent, s) + ["(next step violates)"]}
            break
        if not s.up and holes(s) is not None:
            res.hole_states += 1
            if res.hole_example is None:
                res.hole_example = trace(parent, s)
        idle = s.up and not s.queue and s.settle is None and s.recq is None and s.rec_pending is None
        if idle and s.H >= p.ranges and s.C < p.ranges and not settle_possible(s):
            res.stalled += 1
        if s.damaged_commits:
            res.damaged_commit_states += 1
        if s.unrepairable:
            res.unrepairable_states += 1
        done = idle and s.H >= p.ranges and s.C >= p.ranges
        if n == 0 and s.up and not done:
            res.deadlocks += 1
            if res.deadlock_example is None:
                res.deadlock_example = trace(parent, s)
        if done:
            res.terminal += 1
            for r in range(p.ranges):
                if not ever_verified(s, r):
                    res.violation = {"property": "I5", "detail": f"terminal state: range {r} never archived",
                                     "trace": trace(parent, s)}
                    break
            counts = [sum(1 for _, rr, _, _ in s.storage if rr == r) for r in range(p.ranges)]
            dup = sum(c - 1 for c in counts if c > 1)
            res.max_duplicates = max(res.max_duplicates, dup)
            res.terminal_with_duplicates += bool(dup)
            if res.violation:
                break
    res.seconds = round(time.time() - t0, 2)
    return res


def settle_possible(s: State) -> bool:
    for aid, held, at in s.unsettled:
        row = lget(s, aid)
        if row is None or row[1] != VER or not held or (s.C >= row[0] + 1 and s.C > at):
            return True
    return False


def fmt_queue(q: tuple) -> str:
    out = []
    for aid, r, rec, res, sup, handled, err in q:
        flags = ("R" if rec else "-") + (res or "-") + ("s" if sup else "") + ("E" if err else "")
        out.append(f"a{aid}:r{r}:{flags}")
    return "[" + " ".join(out) + "]"


def trace(parent, s) -> list[str]:
    out = []
    while s is not None:
        prev, label, _ = parent[s]
        out.append(f"{label:<30} H={s.H} C={s.C} up={int(s.up)} q={fmt_queue(s.queue)} "
                   f"ledger={[(a, r, st) for a, r, st in s.ledger]}")
        s = prev
    return list(reversed(out))


# ---------------------------------------------------------------- CLI

GRID = [(0, 0, 0, 0), (1, 0, 0, 0), (0, 1, 0, 0), (1, 1, 0, 0), (1, 1, 1, 0), (0, 1, 0, 1), (1, 2, 1, 1)]

# (variant, rows, N, W, fails, crashes, loss, muts, refusals, insert_fails, insert_fix, loss_any)
SWEEP = [
    # (b) #924's invariant: rows written in seal order. W = 1 (no pipelining), 2 and 3.
    *[("v011", "seal", 3, w, f, c, l, m, 0, 0, False, False) for w in (1, 2) for f, c, l, m in GRID],
    # ("v011", "seal", 3, 2, 2, 2, 1, 1, ...) was tried on 2026-11-22: over 25,000,000 states, not completed.
    ("v011", "seal", 3, 3, 1, 1, 1, 0, 0, 0, False, False),
    ("v011", "seal", 3, 3, 1, 1, 1, 1, 0, 0, False, False),
    ("v011", "seal", 4, 2, 1, 1, 1, 0, 0, 0, False, False),
    ("v011", "seal", 4, 2, 2, 1, 1, 0, 0, 0, False, False),
    ("v011", "seal", 4, 2, 1, 2, 1, 1, 0, 0, False, False),
    ("v011", "seal", 4, 3, 1, 1, 0, 0, 0, 0, False, False),
    # (a) no invariant: each task writes its own row (main 08e072a0 .. 367fac2). Smallest first.
    ("v011", "task", 2, 2, 0, 1, 0, 0, 0, 0, False, False),
    ("v011", "task", 2, 1, 0, 1, 0, 0, 0, 0, False, False),
    *[("v011", "task", 3, w, f, c, l, m, 0, 0, False, False) for w in (1, 2) for f, c, l, m in GRID],
    # assumption checks on (b)
    ("v011", "seal", 2, 2, 0, 1, 1, 0, 0, 0, False, True),        # a power loss drops any rows, not a WAL tail
    ("v011", "seal", 3, 2, 1, 1, 1, 0, 0, 0, False, True),
    ("v011", "seal", 2, 2, 0, 1, 1, 0, 0, 0, False, False),       # same bound, WAL tail only
    ("v011", "seal", 3, 2, 1, 0, 0, 0, 1, 0, False, False),       # one refused hand-back
    # PR #924's insert-error branch (later windows still recorded), and the proposed fix
    ("v011", "seal", 2, 2, 0, 1, 0, 0, 0, 1, False, False),
    ("v011", "seal", 2, 2, 0, 1, 0, 0, 0, 1, True, False),
    ("v011", "seal", 3, 2, 1, 1, 1, 0, 0, 1, True, False),
    ("v011", "seal", 3, 2, 1, 2, 1, 1, 0, 1, True, False),
]

ABL = ("v011-nohandback", "v011-noorder", "v011-nosupersede")
ABLATION = [
    *[(v, "seal", 3, w, f, c, l, m, 0, 0, False, False) for v in ABL for w in (1, 2) for f, c, l, m in GRID],
    *[(v, "seal", 4, 2, 1, 2, 1, 1, 0, 0, False, False) for v in ABL],
]


def _check_row(row: tuple) -> dict:
    try:
        return check(Params(*row)).__dict__
    except RuntimeError as e:  # state limit
        return {"params": Params(*row).__dict__, "error": str(e)}


def run(rows: list, out: Optional[str], jobs: int = 1) -> list:
    results = []
    if jobs > 1:
        import multiprocessing as mp
        with mp.get_context("spawn").Pool(jobs) as pool:
            it = pool.imap(_check_row, rows)
            done = list(it)
    else:
        done = None
    for idx, (v, rw, n, w, f, c, l, m, k, ki, fix, la) in enumerate(rows):
        rd = done[idx] if done is not None else _check_row((v, rw, n, w, f, c, l, m, k, ki, fix, la))
        if "error" in rd:
            print(f"{v} rows={rw} N={n} W={w} fails={f} crashes={c} loss={l} muts={m}: NOT RUN ({rd['error']})", flush=True)
            results.append(rd)
            continue
        r = Result(**rd)
        results.append(rd)
        verdict = "OK" if r.violation is None else f"VIOLATION {r.violation['property']}"
        extra = "".join([f" refusals={k}" if k else "", f" insert_fails={ki}" if ki else "",
                         " insert_fix" if fix else "", " loss_any" if la else ""])
        print(f"{v} rows={rw} N={n} W={w} fails={f} crashes={c} loss={l} muts={m}{extra}: {verdict:<14} "
              f"states={r.states} depth={r.depth} terminal={r.terminal} stalled={r.stalled} deadlocks={r.deadlocks} I7holes={r.hole_states} "
              f"holds={r.holds} D1={r.unrepairable_states} D2={r.damaged_commit_states} max_dup={r.max_duplicates} "
              f"({r.seconds}s)", flush=True)
        if r.violation:
            print("   " + r.violation["detail"], flush=True)
        if out:
            with open(out, "w") as fh:
                json.dump(results, fh, indent=1)
    return results


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--variant", choices=VARIANTS, default="v011")
    ap.add_argument("--rows", choices=("seal", "task"), default="seal")
    ap.add_argument("--ranges", type=int, default=3)
    ap.add_argument("--width", type=int, default=2)
    ap.add_argument("--fails", type=int, default=1)
    ap.add_argument("--crashes", type=int, default=1)
    ap.add_argument("--ledger-loss", type=int, default=0)
    ap.add_argument("--mutations", type=int, default=0)
    ap.add_argument("--refusals", type=int, default=0)
    ap.add_argument("--insert-fails", type=int, default=0)
    ap.add_argument("--insert-fix", action="store_true")
    ap.add_argument("--loss-any", action="store_true")
    ap.add_argument("--sweep", action="store_true", help="configurations (a) and (b) and the assumption checks")
    ap.add_argument("--ablation", action="store_true", help="single-rule ablations on (b)")
    ap.add_argument("--trace", action="store_true", help="print the counterexample / first I7 trace")
    ap.add_argument("--out")
    ap.add_argument("--jobs", type=int, default=1, help="run sweep rows in parallel processes")
    ap.add_argument("--limit", type=int, default=30_000_000, help="state limit per configuration")
    ap.add_argument("--replay", help="labels separated by ';': follow this execution and report where it ends")
    a = ap.parse_args()
    global LIMIT
    LIMIT = a.limit
    if a.replay:
        p = Params(a.variant, a.rows, a.ranges, a.width, a.fails, a.crashes, a.ledger_loss, a.mutations,
                   a.refusals, a.insert_fails, a.insert_fix, a.loss_any)
        s = State(up=True, H=0, C=0, ledger=(), storage=())
        print(f"{'init':<30} H={s.H} C={s.C}")
        for lab in [x.strip() for x in a.replay.split(";") if x.strip()]:
            try:
                nxt = [ns for label, ns in successors(s, p) if label == lab]
            except Violation as v:
                print(f"{lab:<30} -> VIOLATION {v.prop}: {v.detail}")
                return 0
            if not nxt:
                try:
                    labels = [label for label, _ in successors(s, p)]
                except Violation as v:
                    labels = [f"(enumeration raises {v.prop})"]
                print(f"{lab:<30} not enabled; enabled: {labels}")
                return 1
            s = normalize(nxt[0], p)
            print(f"{lab:<30} H={s.H} C={s.C} up={int(s.up)} q={fmt_queue(s.queue)} ledger={list(s.ledger)}")
        try:
            for label, _ in successors(s, p):
                pass
        except Violation as v:
            print(f"(next step) -> VIOLATION {v.prop}: {v.detail}")
        return 0
    if a.sweep:
        rows = SWEEP
    elif a.ablation:
        rows = ABLATION
    else:
        rows = [(a.variant, a.rows, a.ranges, a.width, a.fails, a.crashes, a.ledger_loss, a.mutations,
                 a.refusals, a.insert_fails, a.insert_fix, a.loss_any)]
    results = run(rows, a.out, a.jobs)
    if a.trace:
        for r in results:
            for key, t in (("violation", (r["violation"] or {}).get("trace")), ("I7 hole", r["hole_example"])):
                if t:
                    print(f"--- {key} trace ({len(t)} lines)")
                    print("\n".join(t))
    return 0


if __name__ == "__main__":
    sys.exit(main())
