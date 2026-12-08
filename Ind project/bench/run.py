import csv
import math
import statistics
import sys
import time
from pathlib import Path

# Stage 1: Make sure Python can find src/cpu_pi.py and src/gpu_pi.py
ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "src"))

import cpu_pi
import gpu_pi
import torch

# Flip to False on your desktop for the full official benchmark run!
QUICK_MODE = input("Quick mode? (True/False): ").lower() == "true"


# Stage 2: Run one (method, n_samples, workers) config multiple times and return a summary dict
def benchmark_one(
    experiment: str,
    method: str,
    fn,
    n_samples: int,
    workers: int,
    trials: int = 3,
    base_seed: int = 42,
    is_gpu: bool = False,
) -> dict:
    times = []
    errors = []
    last_est = 0.0

    for t in range(trials):
        seed = base_seed + t

        # TODO 1: If is_gpu is True, call torch.cuda.synchronize() before starting the timer
        ...

        t0 = time.perf_counter()
        est = fn(n_samples, workers=workers, seed=seed)

        # TODO 2: If is_gpu is True, call torch.cuda.synchronize() before stopping the timer
        ...

        dt = time.perf_counter() - t0

        # TODO 3: Compute abs_err = abs(est - math.pi) and assert it is < 8.0 / math.sqrt(n_samples)
        abs_err = ...
        ...

        times.append(dt)
        errors.append(abs_err)
        last_est = est

    # TODO 4: Compute median_s = statistics.median(times) and throughput = n_samples / median_s
    median_s = ...
    throughput = ...

    row = {
        "experiment": experiment,
        "method": method,
        "n_samples": n_samples,
        "workers": workers,
        "trials": trials,
        "median_s": round(median_s, 6),
        "min_s": round(min(times), 6),
        "samples_per_sec": round(throughput, 1),
        "pi_est": round(last_est, 8),
        "median_abs_err": round(statistics.median(errors), 8),
    }

    print(
        f"[{experiment:12s}] {method:10s} | N={n_samples:11,d} | w={workers} "
        f"| med={median_s:7.4f}s | err={row['median_abs_err']:.6f}"
    )
    return row


# Stage 4: Save list of result dicts to a CSV file
def save_csv(rows: list[dict], out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = list(rows[0].keys())

    # TODO 5: Open out_path with open(out_path, "w", newline="") as f:
    #         create writer = csv.DictWriter(f, fieldnames=fieldnames)
    #         call writer.writeheader() and writer.writerows(rows)
    pass


# Stage 3: Run both experiments and save results
def main() -> None:
    has_gpu = torch.cuda.is_available()
    print("GPU status:", gpu_pi.get_gpu_info())

    if has_gpu:
        # Warmup GPU once before any timed runs (especially important for AMD ROCm!)
        _ = gpu_pi.estimate_pi_gpu(100_000, seed=0)
        torch.cuda.synchronize()

    trials = 2 if QUICK_MODE else 5
    max_workers = 8
    worker_list = [1, 2, 4, 8]
    rows = []

    # --- Experiment A: Worker Scaling (hold N fixed, sweep workers) ---
    n_worker_sweep = 2_000_000 if QUICK_MODE else 10_000_000
    print(f"\n=== Experiment A: Worker Scaling (N={n_worker_sweep:,}, trials={trials}) ===")

    # 1-core baselines for speedup calculation
    rows.append(benchmark_one("worker_sweep", "serial", cpu_pi.estimate_pi_serial, n_worker_sweep, 1, trials))
    rows.append(benchmark_one("worker_sweep", "numpy", cpu_pi.estimate_pi_numpy, n_worker_sweep, 1, trials))

    # TODO 6: Loop over w in worker_list, and inside it run benchmark_one for:
    #         ("threads", cpu_pi.estimate_pi_threads),
    #         ("procs", cpu_pi.estimate_pi_procs),
    #         ("np_threads", cpu_pi.estimate_pi_numpy_threads)
    #         and append each returned row to `rows`.
    ...

    # --- Experiment B: Sample Size Scaling (sweep N across orders of magnitude) ---
    print(f"\n=== Experiment B: Sample Size Scaling (trials={trials}) ===")

    # Each method has a sensible max N so pure Python doesn't stall the benchmark
    size_plan = [
        ("serial",     cpu_pi.estimate_pi_serial,        1,           [100_000, 1_000_000, 10_000_000], False),
        ("procs",      cpu_pi.estimate_pi_procs,         max_workers, [100_000, 1_000_000, 10_000_000], False),
        ("numpy",      cpu_pi.estimate_pi_numpy,         1,           [100_000, 1_000_000, 10_000_000, 100_000_000], False),
        ("np_threads", cpu_pi.estimate_pi_numpy_threads, max_workers, [100_000, 1_000_000, 10_000_000, 100_000_000], False),
    ]
    if has_gpu:
        gpu_sizes = [1_000_000, 10_000_000, 100_000_000] if QUICK_MODE else [1_000_000, 10_000_000, 100_000_000, 1_000_000_000]
        size_plan.append(("gpu", gpu_pi.estimate_pi_gpu, 1, gpu_sizes, True))

    # TODO 7: Loop over (method, fn, w, n_list, is_gpu) in size_plan,
    #         then loop over n in n_list, call benchmark_one("size_sweep", ...),
    #         and append each row to `rows`.
    ...

    out_path = ROOT_DIR / "bench" / "results.csv"
    save_csv(rows, out_path)
    print(f"\nSaved {len(rows)} benchmark rows to: {out_path}")


if __name__ == "__main__":
    main()
