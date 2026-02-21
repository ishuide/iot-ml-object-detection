# data_analysis/label_stats.py

import os

def analyze_label_sizes(label_dir):
    box_areas = []
    box_wh = []

    for label_name in os.listdir(label_dir):
        if not label_name.endswith(".txt"):
            continue

        label_path = os.path.join(label_dir, label_name)
        with open(label_path, "r") as f:
            for line in f.readlines():
                _, x, y, w, h = map(float, line.split())
                box_areas.append(w * h)
                box_wh.append((w, h))

    print("\n[BOUNDING BOX SIZE STATS]")
    print(f"Total boxes: {len(box_areas)}")
    print(f"Min area: {min(box_areas):.6f}")
    print(f"Max area: {max(box_areas):.6f}")
    print(f"Mean area: {sum(box_areas)/len(box_areas):.6f}")

    return {
        "total_boxes": len(box_areas),
        "min_area": min(box_areas),
        "max_area": max(box_areas),
        "mean_area": sum(box_areas)/len(box_areas)
    }
