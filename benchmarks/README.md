# OS-Atlas Benchmark Lab

Dependency-free Python tool for collecting system metadata and running a deterministic CPU workload.

## Requirements
- Python 3.9+
- Windows, Linux or macOS
- No third-party packages

## Run from repository root
```bash
python benchmarks/run_benchmarks.py --output benchmarks/results/my-machine.json
```
The default run does not write to disk beyond the JSON report. It collects system metadata and runs a CPU workload three times.

Optional temporary-file disk test:
```bash
python benchmarks/run_benchmarks.py --disk-mb 128 --disk-dir ./benchmark-temp --output benchmarks/results/my-machine.json
```
Use a directory on the target storage device, select a modest test size and ensure free space. The temporary test file is deleted afterward.

## Run tests
```bash
python -m unittest discover -s benchmarks -p "test_*.py" -v
```

## Reporting rules
- Preserve the raw JSON report and review it for identifying information before publication.
- Record device model, CPU, RAM, storage model, OS edition/version/build, drivers, Python version, power mode and virtualization status.
- Repeat runs and report median and spread.
- Do not compare different hardware as if the OS were the only variable.
- CPU results include Python interpreter/runtime effects.
- Disk results depend on filesystem, cache, device firmware, free space, encryption and thermal state.
- Never invent missing values; mark them "not measured".

## Limitations
This initial tool does not measure graphics, network throughput, boot time, battery life, application launch time, kernel scheduling latency or real-time guarantees.
