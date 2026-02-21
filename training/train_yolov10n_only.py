#!/usr/bin/env python3
import os
import torch
from ultralytics import YOLO

# ==============================
# PHASE 3 — YOLOv10n TRAINING
# ==============================

DATA_YAML = "data/frozen_dataset/data.yaml"
IMG_SIZE = 960
EPOCHS = 50
CONF_THRES = 0.15
PROJECT_DIR = "runs/nano"
RUN_NAME = "yolov10n"


def main():
    print("=" * 60)
    print("YOLOv10n Training on GPU")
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
    checkpoint = "yolov10n.pt"

    if not os.path.exists(checkpoint):
        print(f"ERROR: Required checkpoint '{checkpoint}' not found.")
        print("ACTION: Download yolov10n.pt manually and place it in project root.")
        return

    print(f"Loading YOLOv10n checkpoint: {checkpoint}")

    try:
        model = YOLO(checkpoint)
    except Exception as e:
        print(f"ERROR: Failed to initialize YOLOv10n: {e}")
        return

    # ------------------------------
    # TRAINING
    # ------------------------------
    print("\nStarting training for YOLOv10n on CUDA:0")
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
    print("YOLOv10n training completed successfully.")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
import os
import torch
from ultralytics import YOLO

# ==============================
# PHASE 3 — YOLOv10n TRAINING
# ==============================

DATA_YAML = "data/frozen_dataset/data.yaml"
IMG_SIZE = 960
EPOCHS = 50
CONF_THRES = 0.15
PROJECT_DIR = "runs/nano"
RUN_NAME = "yolov10n"


def main():
    print("=" * 60)
    print("YOLOv10n Training on GPU")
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
    checkpoint = "yolov10n.pt"

    if not os.path.exists(checkpoint):
        print(f"ERROR: Required checkpoint '{checkpoint}' not found.")
        print("ACTION: Download yolov10n.pt manually and place it in project root.")
        return

    print(f"Loading YOLOv10n checkpoint: {checkpoint}")

    try:
        model = YOLO(checkpoint)
    except Exception as e:
        print(f"ERROR: Failed to initialize YOLOv10n: {e}")
        return

    # ------------------------------
    # TRAINING
    # ------------------------------
    print("\nStarting training for YOLOv10n on CUDA:0")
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
    print("YOLOv10n training completed successfully.")


if __name__ == "__main__":
    main()
