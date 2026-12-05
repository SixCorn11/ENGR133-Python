
import os
import platform
import time
import torch

print(f"OS:            {platform.platform()}")
print(f"Python:        {platform.python_version()}")
print(f"CPU logical:   {os.cpu_count()}")
print(f"PyTorch:       {torch.__version__}")
print(f"CUDA build:    {torch.version.cuda}")
print(f"ROCm/HIP:      {torch.version.hip}")
print(f"GPU available: {torch.cuda.is_available()}")

if not torch.cuda.is_available():
    raise SystemExit("No GPU detected.")

name = torch.cuda.get_device_name(0)
props = torch.cuda.get_device_properties(0)
print(f"GPU [0]:       {name} ({props.total_memory / 1024**3:.1f} GB VRAM, {props.multi_processor_count} SMs/CUs)")

device = torch.device("cuda:0")
n = 10_000_000
g = torch.Generator(device=device).manual_seed(42)

# Warmup
x = torch.rand(1_000_000, device=device, dtype=torch.float32, generator=g)
y = torch.rand(1_000_000, device=device, dtype=torch.float32, generator=g)
_ = ((x * x + y * y) <= 1.0).sum().item()
torch.cuda.synchronize()

# Timed 10M smoke test
t0 = time.perf_counter()
x = torch.rand(n, device=device, dtype=torch.float32, generator=g)
y = torch.rand(n, device=device, dtype=torch.float32, generator=g)
hits = ((x * x + y * y) <= 1.0).sum().item()
torch.cuda.synchronize()
elapsed = time.perf_counter() - t0

print(f"\nSmoke test passed! N={n:,} | pi ≈ {4.0 * hits / n:.6f} | time={elapsed * 1000:.2f} ms")

