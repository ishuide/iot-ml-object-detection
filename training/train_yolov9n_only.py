#!/usr/bin/env python3
import os
import torch
from ultralytics import YOLO

DATA_YAML = "data/frozen_dataset/data.yaml"

def main():
    print("=" * 60)
    print("YOLOv9n Training on GPU")
    print("=" * 60)

    # Verify GPU
    if not torch.cuda.is_available():
        print("ERROR: CUDA GPU not available!")
        return

    print(f"✓ GPU Available: True")
    print(f"✓ GPU Name: {torch.cuda.get_device_name(0)}")
    print(f"✓ GPU Count: {torch.cuda.device_count()}")
    print()

    # Load model (use yolo26n.pt as checkpoint for yolov9n)
    checkpoint = "yolo26n.pt" if os.path.exists("yolo26n.pt") else "yolov9n"
    print(f"Loading model from: {checkpoint}")

    model = YOLO(checkpoint)

    print("\nStarting training for yolov9n on CUDA:0...")
    print("-" * 60)

    model.train(
        data=DATA_YAML,
        imgsz=960,
        epochs=50,
        device="cuda:0",
        conf=0.35,
        project="runs/nano",
        name="yolov9n",
        exist_ok=False
    )

    print("-" * 60)
    print("Training completed!")

if __name__ == "__main__":
    main()
