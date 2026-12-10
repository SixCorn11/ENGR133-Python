"""
Course Number: ENGR 13300
Semester: Fall 2026

Description:
    to plot my csv data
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
from pathlib import Path
import matplotlib.pyplot as plt

ROOT_DIR = Path(__file__).resolve().parent.parent #universal pathway 
CSV_PATH = ROOT_DIR / "bench" / "results.csv"
OUT_DIR = ROOT_DIR / "bench" / "plots"


# Load results.csv and convert numeric strings back into int / float
def load_results(csv_path: Path) -> list[dict]:
    rows = []
    with open(csv_path, "r", newline="") as f:
        for row in csv.DictReader(f):
            row["n_samples"] = int(row["n_samples"])
            row["workers"] = int(row["workers"])
            row["trials"] = int(row["trials"])
            row["median_s"] = float(row["median_s"])
            row["median_s"] = float(row["median_s"])
            row["min_s"] = float(row["min_s"])
            row["samples_per_sec"] = float(row["samples_per_sec"])
            row["pi_est"] = float(row["pi_est"])
            row["median_abs_err"] = float(row["median_abs_err"])
            rows.append(row)
        return rows


# Chart 1: all methods — Samples (N) vs. Runtime  (log on both axis to account for large time gaps)
def plot_all_vs_n(rows: list[dict], out_dir: Path) -> None:
    sweep = [r for r in rows if r["experiment"] == "size_sweep"] # filtered subset of CSV so each chart only looks at the experiment it belongs to
    fig, ax = plt.subplots(figsize=(8, 5)) #fig is the png, ax is the plot

    method_labels = [("serial", "Serial Python (1 core)"),("procs", "Python Processes (8 cores)"),("numpy", "NumPy (1 core)"),("np_threads", "NumPy Threads (8 cores)"),("gpu", "GPU (PyTorch)"),] #list of labels, mathcing csv columns to plot axes titles

    for method, label in method_labels:
        #Collect all rows for this method
        pts = []
        for r in sweep:
            if r["method"] == method:
                pts.append(r)
        #Skip if empty, sort by N, then plot once for this method
        if not pts:
            continue
        pts.sort(key=lambda r: r["n_samples"])  #sort n from low to high.

        xs = [r["n_samples"] for r in pts]  # x points in graph
        ys = [r["median_s"] for r in pts]   # y points in graph
        ax.loglog(xs, ys, marker="o", linewidth=2, label=label)

    # Label, save, and close once after all methods are plotted
    ax.set_title("All Methods: Samples (N) vs. Runtime")
    ax.set_xlabel("Number of Samples (N)")
    ax.set_ylabel("Median Runtime (seconds, log scale)")
    ax.grid(True, which="both", alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(out_dir / "all_methods_vs_n.png", dpi=900)
    plt.close(fig)



# Chart 2: Single-Core vs. Multi-Core (Pure Python & NumPy on the same chart)
def plot_single_vs_multi(rows: list[dict], out_dir: Path) -> None:
    sweep = [r for r in rows if r["experiment"] == "worker_sweep"]
    n_fixed = sweep[0]["n_samples"]
    worker_ticks = sorted({r["workers"] for r in sweep if r["method"] == "procs"})

    # 1-core baselines as flat dashed reference lines
    t_serial = next(r["median_s"] for r in sweep if r["method"] == "serial")
    t_numpy = next(r["median_s"] for r in sweep if r["method"] == "numpy")

    fig, ax = plt.subplots(figsize=(8, 5))

    ax.axhline(t_serial, linestyle="--", color="tab:blue", alpha=0.6, label="Serial Python (1-core baseline)")
    ax.axhline(t_numpy, linestyle="--", color="tab:green", alpha=0.6, label="NumPy (1-core baseline)")

    series = [("threads", "Pure Python Threads (multi-core)"), ("procs", "Pure Python Processes (multi-core)"), ("np_threads", "NumPy Threads (multi-core)"),]

    for method, label in series:
        pts = sorted([r for r in sweep if r["method"] == method], key=lambda r: r["workers"]) #compressed for loop, identaical to the one in chart 1

        xs = [r["workers"] for r in pts]
        ys = [r["median_s"] for r in pts]
        ax.plot(xs, ys, marker="o", linewidth=2, label=label)
    
    ax.set_title(f"Single-Core vs. Multi-Core Scaling (N = {n_fixed:,})")
    ax.set_xlabel("Number of Workers")
    ax.set_ylabel("Median Runtime (seconds)")
    ax.set_ylim(bottom=0) 
    ax.set_xticks(worker_ticks)
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(out_dir / "single_vs_multi.png", dpi=900)
    plt.close(fig)

# Chart 3: GPU Only — Samples (N) vs. Runtime
def plot_gpu_vs_n(rows: list[dict], out_dir: Path) -> None:
    pts = sorted([r for r in rows if r["experiment"] == "size_sweep" and r["method"] == "gpu"], key=lambda r: r["n_samples"],)
    if not pts:
        print("No GPU rows found in CSV")
        return

    xs = [r["n_samples"] for r in pts]
    ys = [r["median_s"] for r in pts]

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.semilogx(xs, ys, marker="o", linewidth=2, color="tab:red", label="GPU (PyTorch)")

    # Label each point with its exact time in milliseconds
    for x, y in zip(xs, ys):
        ax.annotate(f"{y * 1000:.1f} ms", (x, y), textcoords="offset points", xytext=(0, 8), ha="center")

    ax.set_title("GPU Scaling: Samples (N) vs. Runtime")
    ax.set_xlabel("Number of Samples (N, log scale)")
    ax.set_ylabel("Median Runtime (seconds)")
    ax.grid(True, which="both", alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(out_dir / "gpu_vs_n.png", dpi=900)
    plt.close(fig)



def main() -> None:
    bench_dir = ROOT_DIR / "bench" #universal pathway
    csv_files = sorted(bench_dir.glob("results_*.csv")) #lexicoded (dict order) pathlib return list for finding the csv

    if not csv_files:
        raise FileNotFoundError(f"No results_*.csv files found in {bench_dir}. Run bench/run.py first!")

    for csv_path in csv_files:
        # "results_amd_radeon_rx_7900_gre" -> "amd_radeon_rx_7900_gre"
        tag = csv_path.stem.removeprefix("results_")
        out_dir = bench_dir / "plots" / tag #find path
        out_dir.mkdir(parents=True, exist_ok=True) #make folder

        rows = load_results(csv_path)
        print(f"Loaded {len(rows)} rows from {csv_path.name}")

        plot_all_vs_n(rows, out_dir)
        plot_single_vs_multi(rows, out_dir)
        plot_gpu_vs_n(rows, out_dir)
        print(f"  -> Saved charts to: {out_dir}")


if __name__ == "__main__":
    main()
