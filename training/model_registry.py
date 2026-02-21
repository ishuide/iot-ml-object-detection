MODEL_REGISTRY = {
    "yolov8s": {
        "type": "baseline",
        "imgsz": 960,
        "epochs": 50,
        "conf": 0.25,
        "nms": True,
    },
    "yolov9n": {
        "type": "nano",
        "imgsz": 960,
        "epochs": 50,
        "conf": 0.35,
        "nms": True,
    },
    "yolov10n": {
        "type": "nano",
        "imgsz": 960,
        "epochs": 50,
        "conf": 0.15,
        "nms": False,
    },
    "yolov11n": {
        "type": "nano",
        "imgsz": 960,
        "epochs": 50,
        "conf": 0.35,
        "nms": True,
    },
}

__all__ = ["MODEL_REGISTRY"]
