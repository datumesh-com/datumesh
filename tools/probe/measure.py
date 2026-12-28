#!/usr/bin/env python3
"""measure.py <rows> <rounds> <bin_without> <bin_with> : the same three cold questions with two builds of ONE commit, each from a
fresh copy of one home, in the order A B B A, processor time (user + system) of the child and its peak memory. First a control
(the build without against a copy of itself), then the real comparison. Portable: POSIX wait4, Windows GetProcessTimes."""
import json, os, shutil, subprocess, sys, tempfile, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__))
ROWS, ROUNDS, BIN_A, BIN_B = int(sys.argv[1]), int(sys.argv[2]), os.path.abspath(sys.argv[3]), os.path.abspath(sys.argv[4])
W = tempfile.mkdtemp(prefix="probe"); H = os.path.join(W, "home"); MASTER = os.path.join(W, "master")
WIN = os.name == "nt"
if WIN:
    import ctypes
    from ctypes import wintypes
    k32, psapi = ctypes.WinDLL("kernel32", use_last_error=True), ctypes.WinDLL("psapi", use_last_error=True)
    class PMC(ctypes.Structure):
        _fields_ = [(n, ctypes.c_size_t) for n in ("cb", "PageFaultCount", "PeakWorkingSetSize", "WorkingSetSize", "QuotaPeakPagedPoolUsage",
                    "QuotaPagedPoolUsage", "QuotaPeakNonPagedPoolUsage", "QuotaNonPagedPoolUsage", "PagefileUsage", "PeakPagefileUsage")]
    k32.GetProcessTimes.argtypes = [wintypes.HANDLE] + [ctypes.POINTER(wintypes.FILETIME)] * 4
    psapi.GetProcessMemoryInfo.argtypes = [wintypes.HANDLE, ctypes.POINTER(PMC), wintypes.DWORD]
    ft = lambda f: ((f.dwHighDateTime << 32) | f.dwLowDateTime) / 1e7

def run(binary, *args):
    """(exit code, user seconds, system seconds, peak MB, stdout text)"""
    out = os.path.join(W, "out.txt")
    with open(out, "wb") as f:
        p = subprocess.Popen([binary, "--home", H, "--offline", *args], stdout=f, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
        if WIN:
            import psutil, time  # the peak working set is read while the child runs (the handle of an exited one answers 0)
            peak = 0
            try:
                ps = psutil.Process(p.pid)
                while p.poll() is None:
                    try: peak = max(peak, ps.memory_info().peak_wset)
                    except psutil.Error: break
                    time.sleep(0.01)
            except psutil.Error: pass
            p.wait()
            c, e, kt, ut = (wintypes.FILETIME() for _ in range(4))
            assert k32.GetProcessTimes(int(p._handle), ctypes.byref(c), ctypes.byref(e), ctypes.byref(kt), ctypes.byref(ut))
            res = (p.returncode, ft(ut), ft(kt), peak / 1048576)
        else:
            _, status, ru = os.wait4(p.pid, 0)
            p.returncode = 0  # the status is read from wait4
            code = os.waitstatus_to_exitcode(status)
            div = 1048576 if sys.platform == "darwin" else 1024  # ru_maxrss: bytes on the Mac, kilobytes on Linux
            res = (code, ru.ru_utime, ru.ru_stime, ru.ru_maxrss / div)
    return (*res, open(out, encoding="utf-8", errors="replace").read())

def fresh():
    shutil.rmtree(H, ignore_errors=True); shutil.copytree(MASTER, H)

if True:
    d = os.path.join(W, "d")
    subprocess.run([sys.executable, os.path.join(HERE, "mk.py"), str(ROWS), "plain", d], check=True, stdout=subprocess.DEVNULL)
    os.makedirs(H)
    for f in ("classes", "cells"):
        r = run(BIN_A, "publish", os.path.join(d, f + ".jsonl")); assert r[0] == 0, r[4][-800:]
        print("publish", f, "cpu", round(r[1] + r[2], 2), flush=True)
    shutil.copytree(H, MASTER)
Q = [f'local.invalid/acc/lowest(account: "1200", from: {a}, to: {b})' for a, b in (("2025-01-01", "2025-03-31"), ("2025-04-01", "2025-06-30"), ("2025-07-01", "2025-09-30"))]
val = {}
copy_b = os.path.join(W, "copy-of-A" + (".exe" if WIN else "")); shutil.copy(BIN_A, copy_b)

def one(binary):
    fresh(); us = ss = 0.0; mm = 0.0
    for q in Q:
        c, u, s, m, o = run(binary, "get", q); assert c == 0, (binary, o[-500:])
        v = json.loads(o.split("\n")[0])["receipt"]["value"]; assert val.setdefault(q, v) == v, (binary, q, v, val[q])
        us += u; ss += s; mm = max(mm, m)
    return us + ss, mm

def experiment(name, a, b):
    tot = {"A": [], "B": []}; mem = {"A": 0.0, "B": 0.0}; prog = {"A": a, "B": b}
    for rnd in range(ROUNDS):
        for k in "ABBA":
            t, m = one(prog[k]); tot[k].append(t); mem[k] = max(mem[k], m)
            print(f"{name} round {rnd+1} {k}: cpu {t:7.2f} s  peak {m:6.0f} MB", flush=True)
    ma, mb = st.mean(tot["A"]), st.mean(tot["B"])
    sa, sb = max(tot["A"]) - min(tot["A"]), max(tot["B"]) - min(tot["B"])
    print(f"RESULT {name}: A mean {ma:.2f} (from {min(tot['A']):.2f} to {max(tot['A']):.2f}, sd {st.stdev(tot['A']):.2f}, peak {mem['A']:.0f} MB)")
    print(f"RESULT {name}: B mean {mb:.2f} (from {min(tot['B']):.2f} to {max(tot['B']):.2f}, sd {st.stdev(tot['B']):.2f}, peak {mem['B']:.0f} MB)")
    # the paired difference of each round (mean of its two B runs minus mean of its two A runs): the slow drift of a shared machine
    # moves A and B of one round together, so it cancels here
    pd = [(tot["B"][2*i] + tot["B"][2*i+1]) / 2 - (tot["A"][2*i] + tot["A"][2*i+1]) / 2 for i in range(ROUNDS)]
    print(f"RESULT {name}: paired difference B - A per round: mean {st.mean(pd):+.2f}, from {min(pd):+.2f} to {max(pd):+.2f}, sd {st.stdev(pd):.2f}  ({', '.join(f'{x:+.2f}' for x in pd)})")
    sp = max(sa, sb); diff = mb - ma
    touch = not (max(tot['B']) < min(tot['A']) or max(tot['A']) < min(tot['B']))
    print(f"RESULT {name}: B - A = {diff:+.2f} s ({100*diff/ma:+.1f} %), spread (widest range) {sp:.2f} s, ranges {'touch' if touch else 'do not touch'}, "
          f"difference / spread = {abs(diff)/sp if sp else float('inf'):.1f}", flush=True)

print("rows", ROWS, "rounds", ROUNDS, "A", BIN_A, "B", BIN_B)
experiment("CONTROL (without, against a copy of itself)", BIN_A, copy_b)
experiment("REAL (A without mimalloc, B with mimalloc)", BIN_A, BIN_B)
print("values equal:", {q[-30:]: v for q, v in val.items()})
