"""Diagnostic: one BGL run-mode run, user vs system CPU from wait4. Usage: S=<scratch> VTOP_BUILD=<b> python diag_rusage.py <compression> <checksum> <width> <sample 0|1> <tag>"""
import os, sys, time, subprocess, shutil, json
from pathlib import Path
REPO=Path(__file__).resolve().parents[4]
sys.path.insert(0, str(REPO/"research/experiments/lib"))
from vtoplab import Run, Variant, DATASET_FILES, VTOP_BUILD
comp, ck, conc, do_sample, tag = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]=="1", sys.argv[5]
S=Path(os.environ["S"])
root=S/"prof"/f"{VTOP_BUILD}-{tag}"
shutil.rmtree(root, ignore_errors=True)
v=Variant(tag, checksum=ck, compression=comp, strong=(ck!="none"), concurrency=conc)
run=Run(root, v, {"bgl": DATASET_FILES["bgl"]})
t0=time.perf_counter(); p=run.start()
sp=None
if do_sample:
    time.sleep(0.4)
    sp=subprocess.Popen(["sample", str(p.pid), "2", "1", "-file", str(S/f"sample-{VTOP_BUILD}-{tag}.txt")], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
while not run.drained() and time.perf_counter()-t0<300: time.sleep(0.01)
wall=time.perf_counter()-t0
if sp: sp.wait()
p.send_signal(15); _,st,ru=os.wait4(p.pid,0)
print(json.dumps(dict(build=VTOP_BUILD,tag=tag,wall=round(wall,3),utime=round(ru.ru_utime,3),stime=round(ru.ru_stime,3),rss_mib=round(ru.ru_maxrss/2**20,1),minflt=ru.ru_minflt,majflt=ru.ru_majflt,nvcsw=ru.ru_nvcsw,nivcsw=ru.ru_nivcsw,inblock=ru.ru_inblock,oublock=ru.ru_oublock)))
[shutil.rmtree(d, ignore_errors=True) for d in (run.objects, run.work, run.input)]
