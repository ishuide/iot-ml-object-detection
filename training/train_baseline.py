import torch
from ultralytics import YOLO
from .model_registry import MODEL_REGISTRY

DATA_YAML = "data/frozen_dataset/data.yaml"

def train_baseline():
    # ENFORCE GPU-ONLY EXECUTION
    if not torch.cuda.is_available():
        raise RuntimeError("❌ CUDA/GPU is not available. GPU-only execution required!")
    
    device_id = 0  # GPU device ID
    print(f"[INFO] GPU Available: {torch.cuda.is_available()}")
    print(f"[INFO] GPU Device: {torch.cuda.get_device_name(device_id)}")
    print(f"[INFO] GPU Memory: {torch.cuda.get_device_properties(device_id).total_memory / 1e9:.1f} GB")
    
    cfg = MODEL_REGISTRY["yolov8s"]
    print(f"[INFO] Training config: {cfg}")
    print(f"[INFO] Data YAML path: {DATA_YAML}")

    print("[INFO] Loading YOLO model...")
    model = YOLO("yolov8s.pt")
    print("[INFO] Model loaded successfully.")
    
    print("[INFO] Starting training...")
    results = model.train(
        data=DATA_YAML,
        imgsz=cfg["imgsz"],
        epochs=cfg["epochs"],
        device=0,  # STRICT GPU: device 0 (RTX 2050)
        conf=cfg["conf"],
        project="runs/baseline",
        name="yolov8s",
        exist_ok=False,
        amp=True,  # Automatic Mixed Precision on GPU
        single_cls=False,
        verbose=True
    )
    print("[INFO] Training completed.")
    print(f"[INFO] Results saved to: {results.save_dir}")
    return results

if __name__ == "__main__":
    train_baseline()
