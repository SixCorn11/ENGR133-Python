"""
Course Number: ENGR 13300
Semester: Fall 2026

Description:
    main testing file
Assignment Information:
    Assignment:     ind project
    Team ID:        SC1-01
    Author:         Nathaniel Kuo, kuo149@purdue.edu
    Date:           12/6/26

Contributors:
    `Name, login@purdue [repeat for each]`

    My contributor(s) helped me:
    [ ] understand the assignment expectations without
        telling me how they will approach it.
    [ ] understand different ways to think about a solution
        without helping me plan my solution.
    [ ] think through the meaning of a specific error or
        bug present in my code without looking at my code.
    Note that if you helped somebody else with their code, you
    have to list that person as a contributor here as well.

Academic Integrity Statement:
    I have not used source code obtained from any unauthorized
    source, either modified or unmodified; nor have I provided
    another student access to my code.  The project I am
    submitting is my own original work.
"""
import csv
import math
import statistics
import sys
import time
import re
import socket
from pathlib import Path

# 1: universal path to the UDFs no matter the structure (idea by my friend so he could run it)
ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "src"))

import cpu_pi

# 2: Run one (method, n_samples, workers) config multiple times and return a summary dict
def benchmark(experiment: str, method: str, fn, n_samples: int, workers: int, trials: int = 3, base_seed: int = 42, is_gpu: bool = False,) -> dict:
    if is_gpu == True:
        import torch
    times = []
    errors = []
    last_est = 0.0

    for t in range(trials):
        dots = "." * ((t % 3) + 1) #i wanted a way to see if the process was still running instead of blindly waiting.
        print(f"\r[{experiment:12s}] {method:10s} | N={n_samples:11,d} | w={workers} | running trial {t+1}/{trials}{dots:<3}", end="", flush=True,)
        seed = base_seed + t

        if is_gpu == True: #need to sync gpu so it doesnt start when there is load/no load on the gpu/start timer on idle gpu.
            torch.cuda.synchronize()
        t0 = time.perf_counter()
        est = fn(n_samples, workers=workers, seed=seed)

        if is_gpu == True:
            torch.cuda.synchronize() #same as before, need to clear the gpu load before stopping the timer.
        dt = time.perf_counter() - t0

        abs_err = abs(est - math.pi) #enfore a maxiunm error threshold. 
        assert abs_err < 8.0 / math.sqrt(n_samples), f"Error too large: Try a different seed? {abs_err}"

        times.append(dt)
        errors.append(abs_err)
        last_est = est

    median_s = statistics.median(times)
    throughput = n_samples / median_s if median_s > 0 else 0

    row = {"experiment": experiment, "method": method, "n_samples": n_samples, "workers": workers, "trials": trials, "median_s": round(median_s, 6), "min_s": round(min(times), 6), "samples_per_sec": round(throughput, 1), "pi_est": round(last_est, 8), "median_abs_err": round(statistics.median(errors), 8),}

    print(f"[{experiment:12s}] {method:10s} | N={n_samples:11,d} | w={workers} " f"| med={median_s:7.4f}s | err={row['median_abs_err']:.6f}")
    return row

#tags my csv with device hardware id
def get_machine_tag(has_gpu: bool) -> str:
    if has_gpu:
        import torch
        raw = torch.cuda.get_device_name(0)
    else:
        raw = socket.gethostname()
    # Turn "AMD Radeon RX 7900 GRE" -> "amd_radeon_rx_7900_gre"
    return re.sub(r"[^a-zA-Z0-9]+", "_", raw).strip("_").lower()


#4: Save list of result dicts to a CSV file
def save_csv(rows: list[dict], out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True) #universal output path for the csv file, no matter the structure of the project. (idea by my friend so he could run it)
    fieldnames = list(rows[0].keys())

    with open(out_path, "w", newline="") as f: #create the csv file for the data.
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

#3: Run both experiments and save results
def main():
    import gpu_pi #import within the test so it doesnt call the cpu during a gpu test so it doesnt restart and create a new interpeter.
    import torch
    ans = input("Quick mode? (y/n): ").strip().lower()
    quick_mode = ans in ("y", "yes", "true", "t")
    has_gpu = torch.cuda.is_available()
    print("GPU status:", gpu_pi.get_gpu_info())

    if has_gpu:
        # Warmup GPU once before any timed runs, so that the first timed run isn't slower due to lazy initialization (kernel compilation).
        _ = gpu_pi.estimate_pi_gpu(100_000, seed=0)
        torch.cuda.synchronize()

    trials = 2 if quick_mode else 5
    max_workers = 8
    worker_list = range(1, 9)
    rows = []

    # --- A: Worker Scaling (hold N fixed, sweep workers) ---
    if quick_mode:
        n_worker_sweep = 2_000_000     
    else:
        n_worker_sweep = 10_000_000
    print(f"\n---- A: Worker Scaling (N={n_worker_sweep:,}, trials={trials}) ----")

    # 1-core baselines for speedup calculation
    rows.append(benchmark("worker_sweep", "serial", cpu_pi.estimate_pi_serial, n_worker_sweep, 1, trials))
    rows.append(benchmark("worker_sweep", "numpy", cpu_pi.estimate_pi_numpy, n_worker_sweep, 1, trials))

    for w in worker_list:
        rows.append(benchmark("worker_sweep", "threads", cpu_pi.estimate_pi_threads, n_worker_sweep, w, trials))
        rows.append(benchmark("worker_sweep", "procs", cpu_pi.estimate_pi_processes, n_worker_sweep, w, trials))
        rows.append(benchmark("worker_sweep", "np_threads", cpu_pi.estimate_pi_numpy_threads, n_worker_sweep, w, trials))

    # --- B: Sample Size Scaling (sweep N across orders of magnitude) ---
    print(f"\n---- B: Sample Size Scaling (trials={trials}) ----")

    # Each method has a max N so pure Python doesn't stall the benchmark. (numoy can handle much large N than pure python.)
    size_plan = [("serial", cpu_pi.estimate_pi_serial, 1, [100_000, 1_000_000, 10_000_000], False), ("procs", cpu_pi.estimate_pi_processes, max_workers, [100_000, 1_000_000, 10_000_000], False), ("numpy", cpu_pi.estimate_pi_numpy, 1, [1_000, 10_000, 100_000, 1_000_000, 10_000_000, 100_000_000], False),("np_threads", cpu_pi.estimate_pi_numpy_threads, max_workers, [100_000, 1_000_000, 10_000_000, 100_000_000], False),]
    if has_gpu:
        gpu_sizes = [1_000, 10_000, 100_000, 1_000_000, 10_000_000, 100_000_000] if quick_mode else [1_000, 10_000, 100_000, 1_000_000, 10_000_000, 100_000_000, 1_000_000_000]
        size_plan.append(("gpu", gpu_pi.estimate_pi_gpu, 1, gpu_sizes, True)) #nested loop so i dont write call estimate 18 times in a  row.

#looping benchmarks (i dont wanna write all the tests)
    for method, fn, w, n_list, is_gpu in size_plan: #use turple because we have a set list of varibles to call.
        for n in n_list:
            rows.append(benchmark("size_sweep", method, fn, n, w, trials, is_gpu=is_gpu)) #is_gpu=gpu bypass calling seed again. -> true/false

    tag = get_machine_tag(has_gpu)
    out_path = ROOT_DIR / "bench" / f"results_{tag}.csv"
    save_csv(rows, out_path)
    print(f"\nSaved {len(rows)} benchmark rows to: {out_path}")

if __name__ == "__main__":
    main()
