#!/usr/bin/env python3
import os
import torch
from ultralytics import YOLO

# ==============================
# PHASE 3 — YOLOv11n TRAINING
# ==============================

DATA_YAML = "data/frozen_dataset/data.yaml"
IMG_SIZE = 960
EPOCHS = 50
CONF_THRES = 0.35
PROJECT_DIR = "runs/nano"
RUN_NAME = "yolo11n"


def main():
    print("=" * 60)
    print("YOLO11n Training on GPU")
    print("=" * 60)

    # ------------------------------
    # GPU SANITY CHECK
    # ------------------------------
    if not torch.cuda.is_available():
        print("ERROR: CUDA GPU not available!")
        return

    print(f"✓ GPU Available: True")
    print(f"✓ GPU Name: {torch.cuda.get_device_name(0)}")
    print(f"✓ GPU Count: {torch.cuda.device_count()}")
    print()

    # ------------------------------
    # MODEL CHECKPOINT
    # ------------------------------
    checkpoint = "yolo11n.pt"

    if not os.path.exists(checkpoint):
        print(f"ERROR: Required checkpoint '{checkpoint}' not found.")
        print("ACTION: Download yolov11n.pt and place it in project root.")
        return

    print(f"Loading YOLO11n checkpoint: {checkpoint}")

    try:
        model = YOLO(checkpoint)
    except Exception as e:
        print(f"ERROR: Failed to initialize YOLO11n: {e}")
        return

    # ------------------------------
    # TRAINING
    # ------------------------------
    print("\nStarting training for YOLOv11n on CUDA:0")
    print("-" * 60)

    model.train(
        data=DATA_YAML,
        imgsz=IMG_SIZE,
        epochs=EPOCHS,
        device="cuda:0",
        conf=CONF_THRES,
        project=PROJECT_DIR,
        name=RUN_NAME,
        exist_ok=False
    )

    print("-" * 60)
    print("YOLOv11n training completed successfully.")


if __name__ == "__main__":
    main()
