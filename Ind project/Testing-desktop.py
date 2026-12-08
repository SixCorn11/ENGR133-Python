import math
import time
import torch


def estimate_pi_gpu(
    n_samples: int = 100_000_000,
    batch_size: int = 10_000_000,
    seed: int = 12345,
) -> tuple[float, float]:
    """Estimate pi on GPU using batched Monte Carlo sampling."""
    assert torch.cuda.is_available(), "No ROCm/CUDA GPU detected by PyTorch."
    device = torch.device("cuda")
    gen = torch.Generator(device=device).manual_seed(seed)

    # Warmup GPU kernel so first-launch overhead isn't counted
    _ = torch.rand(1024, device=device, generator=gen)
    torch.cuda.synchronize()

    t0 = time.perf_counter()
    inside = 0
    remaining = n_samples
    while remaining > 0:
        b = min(batch_size, remaining)
        x = torch.rand(b, device=device, generator=gen, dtype=torch.float32)
        y = torch.rand(b, device=device, generator=gen, dtype=torch.float32)
        inside += int((x * x + y * y <= 1.0).sum().item())
        remaining -= b

    torch.cuda.synchronize()
    dt = time.perf_counter() - t0
    return 4.0 * inside / n_samples, dt


if __name__ == "__main__":
    n = 100_000_000
    tol = 5.0 / math.sqrt(n)

    print("Device:", torch.cuda.get_device_name(0))
    est1, dt1 = estimate_pi_gpu(n_samples=n, seed=12345)
    est2, _ = estimate_pi_gpu(n_samples=n, seed=12345)

    err = abs(est1 - math.pi)
    assert err < tol, f"Accuracy check failed: err={err:.6f} >= {tol:.6f}"
    assert est1 == est2, f"Reproducibility check failed: {est1} != {est2}"

    print(
        f"GPU Monte Carlo | N={n:,} | pi={est1:.6f} | "
        f"err={err:.6f} | time={dt1:.3f}s | PASS"
    )