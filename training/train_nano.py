import os
import torch
from ultralytics import YOLO
from model_registry import MODEL_REGISTRY

DATA_YAML = "data/frozen_dataset/data.yaml"

def train_nano_models():
    # Verify GPU is available
    if not torch.cuda.is_available():
        print("ERROR: CUDA GPU not available. Aborting.")
        return
    
    print(f"GPU Available: {torch.cuda.is_available()}")
    print(f"GPU Name: {torch.cuda.get_device_name(0)}")
    print(f"GPU Count: {torch.cuda.device_count()}\n")
    
    for model_name, cfg in MODEL_REGISTRY.items():
        if cfg["type"] != "nano":
            continue

        print(f"\nProcessing {model_name}")

        trained_ckpt = f"runs/nano/{model_name}/weights/best.pt"
        if os.path.exists(trained_ckpt):
            print(f"SKIPPING {model_name}: already trained")
            continue

        # Try local .pt file first, fall back to alternative checkpoint
        weight_path = f"{model_name}.pt"
        if os.path.exists(weight_path):
            model_spec = weight_path
        elif model_name == "yolov9n" and os.path.exists("yolo26n.pt"):
            # Use yolo26n as fallback for yolov9n (similar nano size)
            model_spec = "yolo26n.pt"
            print(f"Note: {model_name}.pt not found, using yolo26n.pt as checkpoint")
        else:
            model_spec = model_name
        
        try:
            print(f"Loading model: {model_spec}")
            model = YOLO(model_spec)
        except Exception as e:
            print(f"ERROR: failed to initialize {model_name} ({model_spec}): {e}")
            continue

        model.train(
            data=DATA_YAML,
            imgsz=cfg["imgsz"],
            epochs=cfg["epochs"],
            device="cuda:0",
            conf=cfg["conf"],
            project="runs/nano",
            name=model_name,
            exist_ok=False
        )
if __name__ == "__main__":
    train_nano_models()