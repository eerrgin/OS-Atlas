#!/usr/bin/env python3
"""Portable OS-Atlas benchmark tool. Disk testing is opt-in."""
import argparse, json, os, platform, statistics, sys, tempfile, time
from datetime import datetime, timezone
from pathlib import Path

def memory_bytes():
    if sys.platform.startswith("linux"):
        try:
            data = {}
            with open("/proc/meminfo", encoding="ascii") as f:
                for line in f:
                    key, value = line.split(":", 1)
                    if key in ("MemTotal", "MemAvailable"):
                        data[key] = int(value.strip().split()[0]) * 1024
            return {"total_bytes": data.get("MemTotal"), "available_bytes": data.get("MemAvailable"), "source": "/proc/meminfo"}
        except (OSError, ValueError, IndexError):
            pass
    if sys.platform == "win32":
        try:
            import ctypes
            from ctypes import wintypes
            class MEMORYSTATUSEX(ctypes.Structure):
                _fields_ = [("dwLength", wintypes.DWORD), ("dwMemoryLoad", wintypes.DWORD),
                    ("ullTotalPhys", ctypes.c_ulonglong), ("ullAvailPhys", ctypes.c_ulonglong),
                    ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong),
                    ("ullTotalVirtual", ctypes.c_ulonglong), ("ullAvailVirtual", ctypes.c_ulonglong),
                    ("ullAvailExtendedVirtual", ctypes.c_ulonglong)]
            status = MEMORYSTATUSEX()
            status.dwLength = ctypes.sizeof(status)
            if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
                return {"total_bytes": status.ullTotalPhys, "available_bytes": status.ullAvailPhys, "source": "GlobalMemoryStatusEx"}
        except (AttributeError, OSError):
            pass
    return {"total_bytes": None, "available_bytes": None, "source": None}

def cpu_work(limit):
    count = 0
    for n in range(2, limit):
        prime = True
        d = 2
        while d * d <= n:
            if n % d == 0:
                prime = False
                break
            d += 1
        count += int(prime)
    return count

def measure_cpu(limit, repeats):
    samples, expected = [], None
    for _ in range(repeats):
        start = time.perf_counter()
        result = cpu_work(limit)
        samples.append(time.perf_counter() - start)
        if expected is not None and result != expected:
            raise RuntimeError("Inconsistent CPU workload result")
        expected = result
    return {"workload": "count_primes_trial_division", "exclusive_upper_limit": limit,
        "repeats": repeats, "prime_count": expected, "seconds": [round(x, 6) for x in samples],
        "median_seconds": round(statistics.median(samples), 6),
        "note": "Python interpreter workload, not a pure CPU or kernel score."}

def measure_disk(directory, size_mb, chunk_kb):
    directory.mkdir(parents=True, exist_ok=True)
    total = size_mb * 1024 * 1024
    chunk = os.urandom(chunk_kb * 1024)
    fd = tempfile.NamedTemporaryFile(prefix="os-atlas-", suffix=".tmp", dir=directory, delete=False)
    path = Path(fd.name)
    try:
        remaining = total
        start = time.perf_counter()
        with fd:
            while remaining:
                block = chunk[:min(len(chunk), remaining)]
                fd.write(block)
                remaining -= len(block)
            fd.flush()
            os.fsync(fd.fileno())
        write_s = time.perf_counter() - start
        start = time.perf_counter()
        with path.open("rb") as stream:
            while stream.read(len(chunk)):
                pass
        read_s = time.perf_counter() - start
    finally:
        try:
            path.unlink()
        except FileNotFoundError:
            pass
    return {"bytes": total, "write_seconds": round(write_s, 6), "read_seconds": round(read_s, 6),
        "write_mib_per_second": round(size_mb / write_s, 3) if write_s else None,
        "read_mib_per_second": round(size_mb / read_s, 3) if read_s else None,
        "directory": str(directory.resolve()),
        "note": "Single sequential temporary-file test; cache and device effects apply."}

def collect(args):
    return {"schema_version": 1, "collected_at_utc": datetime.now(timezone.utc).isoformat(),
        "system": {"system": platform.system(), "release": platform.release(), "version": platform.version(),
            "machine": platform.machine(), "processor": platform.processor() or None,
            "python_version": platform.python_version(), "python_implementation": platform.python_implementation(),
            "logical_cpu_count": os.cpu_count(), "memory": memory_bytes()},
        "tests": {"cpu": measure_cpu(args.cpu_limit, args.repeats),
            "disk": measure_disk(Path(args.disk_dir), args.disk_mb, args.chunk_kb) if args.disk_mb else None},
        "methodology": {"tool": "OS-Atlas benchmark tool", "tool_version": "0.1.0",
            "limitations": ["Results depend on hardware, thermal state, power mode, background load, drivers and virtualization.",
                "CPU workload measures Python runtime behavior, not the OS in isolation.",
                "Disk test is a simple sequential temporary-file test, not a comprehensive storage benchmark.",
                "Compare only documented equivalent configurations."]}}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output", default="os-atlas-result.json")
    p.add_argument("--cpu-limit", type=int, default=30000)
    p.add_argument("--repeats", type=int, default=3)
    p.add_argument("--disk-mb", type=int, default=0, help="Opt-in disk test size in MiB; 0 disables")
    p.add_argument("--disk-dir", default=".")
    p.add_argument("--chunk-kb", type=int, default=1024)
    a = p.parse_args()
    if a.cpu_limit < 3 or a.repeats < 1 or a.disk_mb < 0 or a.chunk_kb < 1:
        p.error("Invalid test parameters")
    report = collect(a)
    out = Path(a.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("Report:", out.resolve())
    print("Platform:", report["system"]["system"], report["system"]["release"])
    print("CPU median seconds:", report["tests"]["cpu"]["median_seconds"])
    print("Disk test:", "skipped" if report["tests"]["disk"] is None else report["tests"]["disk"])

if __name__ == "__main__":
    main()
