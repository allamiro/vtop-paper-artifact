import os, sys, threading, time, resource
d=sys.argv[1]; nthreads=int(sys.argv[2]); chunk=int(sys.argv[3]); total_files=int(sys.argv[4]); fsync=sys.argv[5]=="1"
FILE=16<<20; buf=os.urandom(chunk)
idx=iter(range(total_files)); lock=threading.Lock()
def worker():
    while True:
        with lock:
            try: i=next(idx)
            except StopIteration: return
        p=os.path.join(d,f"f{i}")
        fd=os.open(p,os.O_WRONLY|os.O_CREAT|os.O_TRUNC,0o600)
        n=0
        while n<FILE:
            n+=os.write(fd,buf)
        if fsync:
            import fcntl; fcntl.fcntl(fd, fcntl.F_FULLFSYNC)
        os.close(fd)
        # read back
        fd=os.open(p,os.O_RDONLY)
        while os.read(fd,1<<20): pass
        os.close(fd); os.unlink(p)
r0=resource.getrusage(resource.RUSAGE_SELF); t0=time.perf_counter()
ts=[threading.Thread(target=worker) for _ in range(nthreads)]; [t.start() for t in ts]; [t.join() for t in ts]
t=time.perf_counter()-t0; r1=resource.getrusage(resource.RUSAGE_SELF)
gib=total_files*FILE/2**30
print(f"threads={nthreads} chunk={chunk} fsync={fsync} GiB={gib:.2f} wall={t:.2f}s MiB/s={gib*1024/t:.0f} user/GiB={(r1.ru_utime-r0.ru_utime)/gib:.2f} sys/GiB={(r1.ru_stime-r0.ru_stime)/gib:.2f}")
