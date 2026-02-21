# system/gpu_check.py

import torch

def gpu_check():
    """
    Validates CUDA availability and GPU properties.
    Fails fast if GPU is not usable.
    """

    if not torch.cuda.is_available():
        raise RuntimeError("CUDA is NOT available. GPU training is mandatory.")

    device = torch.device("cuda")
    props = torch.cuda.get_device_properties(device)

    gpu_info = {
        "gpu_name": props.name,
        "total_vram_gb": round(props.total_memory / (1024 ** 3), 2),
        "compute_capability": f"{props.major}.{props.minor}",
        "multi_processor_count": props.multi_processor_count
    }

    print("\n[GPU CHECK]")
    for k, v in gpu_info.items():
        print(f"{k:25}: {v}")

    # Guardrails specific to your system
    if gpu_info["total_vram_gb"] < 4.0:
        raise RuntimeError("GPU VRAM < 4GB — not suitable for this project.")

    print("\nGPU validation PASSED.\n")
    return gpu_info
if __name__ == "__main__":
    gpu_check()