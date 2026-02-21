# data_analysis/image_stats.py

import os
from PIL import Image
from collections import Counter

def analyze_image_resolutions(image_dir):
    resolutions = []

    for img_name in os.listdir(image_dir):
        if not img_name.lower().endswith((".jpg", ".png", ".jpeg")):
            continue
        img_path = os.path.join(image_dir, img_name)
        with Image.open(img_path) as img:
            resolutions.append(img.size)  # (width, height)

    counter = Counter(resolutions)

    print("\n[IMAGE RESOLUTION STATS]")
    for res, count in counter.items():
        print(f"Resolution {res}: {count} images")

    widths = [w for w, h in resolutions]
    heights = [h for w, h in resolutions]

    stats = {
        "num_images": len(resolutions),
        "min_width": min(widths),
        "max_width": max(widths),
        "min_height": min(heights),
        "max_height": max(heights),
    }

    print("\nSummary:", stats)
    return stats
