# data_analysis/particle_density.py

import os
import statistics

def analyze_particle_density(label_dir):
    counts = []

    for label_name in os.listdir(label_dir):
        if not label_name.endswith(".txt"):
            continue
        label_path = os.path.join(label_dir, label_name)
        with open(label_path, "r") as f:
            counts.append(len(f.readlines()))

    print("\n[PARTICLE DENSITY STATS]")
    print(f"Images analyzed: {len(counts)}")
    print(f"Min particles/image: {min(counts)}")
    print(f"Max particles/image: {max(counts)}")
    print(f"Mean particles/image: {statistics.mean(counts):.2f}")
    print(f"Median particles/image: {statistics.median(counts)}")

    return {
        "min": min(counts),
        "max": max(counts),
        "mean": statistics.mean(counts),
        "median": statistics.median(counts)
    }
