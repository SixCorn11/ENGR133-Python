"""
Course Number: ENGR 13300
Semester: Fall 2026

Description:
    gpu testing file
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
import math
import time
import torch


def get_gpu_info(): #state hardware and software versiom for compatibility.
    if not torch.cuda.is_available():
        return "No compatible GPU detected"
    name = torch.cuda.get_device_name(0)
    backend = f"ROCm/HIP {torch.version.hip}" if torch.version.hip else f"CUDA {torch.version.cuda}"
    return f"{name} ({backend})"


def _gpu_count(n_samples: int, seed: int, batch_size: int = 10_000_000): #GPU equivalent of _np_count: throws n_samples darts in batches and returns total hits.
    device = torch.device("cuda")
    #same concept as cpu. I generate a seed for reproducibility. This is done using torch.Generator.
    gen = torch.Generator(device=device).manual_seed(seed)
    # Keep the running hit total on the GPU as a 64-bit int tensor. We use a tensor so we can do the counting on the GPU without having to copy back and forth to the CPU.
    hits = torch.zeros((), dtype=torch.int64, device=device)
    remaining = n_samples

    # torch.no_grad() tells PyTorch we are not training a neural net. pytorch wants to keep all caclualtions to do deritivites on (ai). we dont need this.
    with torch.no_grad():
        while remaining > 0:
            b = min(batch_size, remaining) 
            # points on the unit square in quad 1. rng seed is used to determine where points land inside said square.
            x = torch.rand(b, generator=gen, device=device, dtype=torch.float32) #generate = gen is a way to not allow the previous batch to land on the same cordinate of points. reseeding.
            y = torch.rand(b, generator=gen, device=device, dtype=torch.float32)

            # same as cpu, we see how many points fall inside the unit circle.
            hits += (x * x + y * y <= 1.0).sum()
            # Update the remaining sample count
            remaining -= b
        
    # Wait for the GPU to finish and pull the single integer back to Python (We do not call during the loop to minize GPU-to-CPU communication overhead)
    return int(hits.item())


# since hits only gives quarter circle, this function scales it to the full unit circle.
def estimate_pi_gpu(n_samples: int, workers: int = 1, seed: int = 42, batch_size: int = 10_000_000):
    if not torch.cuda.is_available():
        raise RuntimeError("No CUDA/ROCm GPU detected by PyTorch.")

    # calculating total hits in quad 1 of circle.
    hits = _gpu_count(n_samples, seed, batch_size=batch_size)
    return 4.0 * hits / n_samples


def main() -> None:
    print("GPU:", get_gpu_info())

    # Warmup
    _ = estimate_pi_gpu(100_000, seed=0) #overhead for first call to GPU is high, so we do a warmup call to get the GPU ready for the real tests. (kernal stuff with amd)
    torch.cuda.synchronize()

    # Test 1: Same N = 10,000,000 as cpu_pi.py, plus N = 100,000,000 to let the GPU be ultizled more. (greater bandwith and parallelism)
    for n in [10_000_000, 100_000_000]:
        torch.cuda.synchronize() #sync with gpu to make sure we are not measuring time for previous calls.
        t0 = time.perf_counter() #start timer
        est = estimate_pi_gpu(n, seed=42) #test
        torch.cuda.synchronize() #sync to make sure task from gpu is complete 
        dt = time.perf_counter() - t0 #stop timer

        tol = 5.0 / math.sqrt(n) #error tolerance 
        assert abs(est - math.pi) < tol, f"GPU accuracy failed at N ={n}:{est}" #force test to fail if error is greater than tolerance.
        print(f"gpu | N = {n:11,d} | pi={est:.6f} | time={dt:.4f}s | PASS")

    # Test 2: Reproducibility
    a = estimate_pi_gpu(1_000_000, seed=42)
    b = estimate_pi_gpu(1_000_000, seed=42)
    assert a == b, f"GPU reproducibility failed: {a} != {b}"
    print("Check (GPU reproducibility): PASS")


if __name__ == "__main__":
    main()
