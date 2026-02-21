# system/env_check.py

import torch
import platform
import sys

def environment_check():
    """
    Validates Python, PyTorch, CUDA, AMP support.
    """

    env_info = {
        "python_version": sys.version.split()[0],
        "os": platform.platform(),
        "torch_version": torch.__version__,
        "cuda_available": torch.cuda.is_available(),
        "torch_cuda_version": torch.version.cuda,
        "amp_supported": torch.cuda.is_available()
    }

    print("\n[ENVIRONMENT CHECK]")
    for k, v in env_info.items():
        print(f"{k:25}: {v}")

    # Hard constraints
    major, minor = map(int, env_info["python_version"].split(".")[:2])
    if major < 3 or (major == 3 and minor < 9):
        raise RuntimeError("Python >= 3.9 required.")

    if not env_info["cuda_available"]:
        raise RuntimeError("CUDA not available — GPU is mandatory.")

    if env_info["torch_cuda_version"] is None:
        raise RuntimeError("PyTorch not built with CUDA support.")

    print("\nEnvironment validation PASSED.\n")
    return env_info
if __name__ == "__main__":
    environment_check()