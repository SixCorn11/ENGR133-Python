"""
Course Number: ENGR 13300
Semester: Fall 2026

Description:
    cpu testing file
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
import math as m
import random
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
import numpy as np


# 1. splitting work (N samples) among the available workers (for parallelization)
def _split_work(n_samples: int, workers: int) -> list[int]:
    base, rem = divmod(n_samples, workers)
    chunks = [] #creating a list of tasks (chunks) for each worker. aka etc [3,3,3] (3 chunks per worker), goal is spread work as evenly as possible.
    for i in range(workers):
        if i < rem:
            chunks.append(base + 1)
        else:
            chunks.append(base)
    return chunks


# 2. How many sample hits inside the ideal range (unit circle with radius 1)
def _py_count(n_samples: int, int_seed: int) -> int:
    rng = random.Random(int_seed)
    hits = 0
    for _ in range(n_samples):
        x = rng.random()
        y = rng.random()
        if x * x + y * y <= 1.0:
            hits += 1
    return hits


# 3. single core pi test. (the 4* is bc we are only sampling the first quadrant of the unit circle)
def estimate_pi_serial(n_samples: int, workers: int = 1, seed: int = 42) -> float:
    hits = _py_count(n_samples, seed)
    return 4.0 * hits / n_samples

# 4. Pure Python across multiple THREADS (GIL-bound)
def estimate_pi_threads(n_samples: int, workers: int = 4, seed: int = 42) -> float:
    #splitting workers again
    chunks = _split_work(n_samples, workers)
    # makeing the same rng seeds for each worker by deriving it from a master seed I set
    child_seeds = np.random.SeedSequence(seed).spawn(workers) 
    int_seeds = []
    for child in child_seeds:
        #converting the master seed back into a python interger seed for each worker (since the child seeds are numpy uint32) (genstate(1) asks for a unit 32 array, [0] pulls the first element of that array, and int() converts it to a python int, (unit32(array) pull unit32 to turn into int))
        int_seeds.append(int(child.generate_state(1)[0]))
    # For threads: (handing each workers its seed and int pair)
    with ThreadPoolExecutor(max_workers=workers) as ex:
        counts = list(ex.map(_py_count, chunks, int_seeds)) #passing py_count 2 lazy list(ex.map). no () to stop from running early. ex.map passes each element of chunks and int_seeds to py_count in parallel.
        #returns a lazy list of results (counts). (lies up the arruas column to column)(calling py_count for each test). Finish with list to close the lazy list and return values.
    total_hits = sum(counts)
    return 4.0 * total_hits / n_samples

# 5. Pure Python across multiple processes (not GIL-bound)
def estimate_pi_processes(n_samples: int, workers: int = 4, seed: int = 42) -> float:
    #splitting workers again
    chunks = _split_work(n_samples, workers)
    # makeing the same rng seeds for each worker by deriving it from a master seed I set
    child_seeds = np.random.SeedSequence(seed).spawn(workers) 
    int_seeds = []
    for child in child_seeds:
        int_seeds.append(int(child.generate_state(1)[0]))
    # For processes: (handing each workers its seed and int pair)
    with ProcessPoolExecutor(max_workers=workers) as ex: #with ... as ex: (Context Manager): Just like with open("file.txt") as f: automatically closes a file when the indented block ends)
        counts = list(ex.map(_py_count, chunks, int_seeds))
    total_hits = sum(counts)
    return 4.0 * total_hits / n_samples

# 6. Helper: Throw n_samples darts using vectorized NumPy (in memory-safe batches)
def _np_count(n_samples: int, seed_seq, batch_size: int = 1_000_000) -> int:
    rng = np.random.default_rng(seed_seq)
    hits = 0
    remaining = n_samples
#return a true false array of the points that fall inside the unit circle. (x^2 + y^2 <= 1) and count them using np.count_nonzero() to get the number of hits.
    while remaining > 0:
        b = min(batch_size, remaining) #how many samples to caclualate per batch (prevent each time from trying to do max samples at once, what min does)
        x = rng.random(b)
        y = rng.random(b)
        hits += int(np.count_nonzero(x * x + y * y <= 1.0))
        remaining -= b #see how much work is left to do from intial n_samples.
    return hits


# 7. Vectorized NumPy on 1 core
def estimate_pi_numpy(n_samples: int, workers: int = 1, seed: int = 42) -> float:
    hits = _np_count(n_samples, np.random.SeedSequence(seed)) #n sample hits on the unit circle (1st quadrant) using numpy
    return 4.0 * hits / n_samples


# 8. Vectorized NumPy across multiple threads.
def estimate_pi_numpy_threads(n_samples: int, workers: int = 4, seed: int = 42) -> float:
    chunks = _split_work(n_samples, workers) #allocating workers 
    child_seeds = np.random.SeedSequence(seed).spawn(workers) #same as before, spliting a master seed into child seeds for each worker
    with ThreadPoolExecutor(max_workers=workers) as ex:
        counts = list(ex.map(_np_count, chunks, child_seeds)) 
    total_hits = sum(counts)
    return 4.0 * total_hits / n_samples



#Testing code
def main():
    # Check 1: _split_work
    assert _split_work(10, 3) == [4, 3, 3], f"Got {_split_work(10, 3)}" #force the code to run at a error margin, stops if the program if it exceeds the error allowed
    print("Check 1 (_split_work): PASS")

    # Check 2: estimate_pi_serial accuracy & reproducibility
    n = 1_000_000
    t0 = time.perf_counter()
    est1 = estimate_pi_serial(n, workers=1, seed=42)
    dt = time.perf_counter() - t0
    est2 = estimate_pi_serial(n, workers=1, seed=42)

    assert abs(est1 - m.pi) < 5.0 / m.sqrt(n), "Accuracy failed"
    assert est1 == est2, "Reproducibility failed"
    print(f"Check 2 (serial): pi={est1:.6f} | time={dt:.3f}s | PASS")
    # Check 3: Threads vs. Processes at N = 10,000,000
    n_big = 10_000_000
    w = 8
    print(f"\n--- Part B: N={n_big:,}, workers={w} ---")
    for name, fn in [("serial", estimate_pi_serial), ("threads", estimate_pi_threads), ("procs", estimate_pi_processes),]:
        t0 = time.perf_counter()
        est = fn(n_big, workers=w, seed=42)
        dt = time.perf_counter() - t0
        assert abs(est - m.pi) < 5.0 / m.sqrt(n_big), f"{name} accuracy failed"
        print(f"{name:8s} | pi={est:.6f} | time={dt:.3f}s | PASS")

    # Check 4: Threads and Processes must return the exact same pi for the same seed
    assert estimate_pi_threads(100_000, workers=4, seed=42) == estimate_pi_processes(100_000, workers=4, seed=42), "Stream parity failed!"
    print("Check 4 (threads == procs parity): PASS")
        # Check 5: NumPy (1 core) vs. NumPy Threads (8 cores, GIL released!)
    print(f"\n--- Part C: NumPy at N={n_big:,}, workers={w} ---")
    for name, fn in [("numpy", estimate_pi_numpy),("np_threads", estimate_pi_numpy_threads),]:
        t0 = time.perf_counter()
        est = fn(n_big, workers=w, seed=42)
        dt = time.perf_counter() - t0
        assert abs(est - m.pi) < 5.0 / m.sqrt(n_big), f"{name} accuracy failed"
        print(f"{name:10s} | pi={est:.6f} | time={dt:.3f}s | PASS")

    # Check 6: Reproducibility for numpy_threads
    assert estimate_pi_numpy_threads(100_000, workers=4, seed=42) == estimate_pi_numpy_threads(100_000, workers=4, seed=42), "NumPy threads reproducibility failed!"
    print("Check 6 (np_threads reproducibility): PASS")

if __name__ == "__main__":
    main()