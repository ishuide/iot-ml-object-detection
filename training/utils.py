import torch

def verify_gpu():
    """Verify GPU availability and print GPU/CUDA/PyTorch information."""
    assert torch.cuda.is_available(), "CUDA NOT AVAILABLE"
    print("GPU:", torch.cuda.get_device_name(0))
    print("CUDA:", torch.version.cuda)
    print("Torch:", torch.__version__)

if __name__ == "__main__":
    verify_gpu()
