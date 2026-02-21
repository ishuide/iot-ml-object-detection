"""High-level orchestration for dataset analysis.

This module is imported by main.py, so keep imports lightweight and avoid side effects.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Union

from .image_stats import analyze_image_resolutions
from .label_stats import analyze_label_sizes
from .particle_density import analyze_particle_density


PathLike = Union[str, Path]


def run_data_analysis(image_dir: PathLike, label_dir: PathLike) -> Dict[str, Any]:
    print("\n========== PHASE 1: DATA ANALYSIS ==========", flush=True)

    image_dir_p = Path(image_dir)
    label_dir_p = Path(label_dir)

    # Be friendly in early setup: create empty dirs so the pipeline can run end-to-end.
    if not image_dir_p.exists():
        image_dir_p.mkdir(parents=True, exist_ok=True)
        print(f"[INFO] Created missing image directory: {image_dir_p}", flush=True)

    if not label_dir_p.exists():
        label_dir_p.mkdir(parents=True, exist_ok=True)
        print(f"[INFO] Created missing label directory: {label_dir_p}", flush=True)

    image_stats = analyze_image_resolutions(image_dir_p)
    label_stats = analyze_label_sizes(label_dir_p)
    density_stats = analyze_particle_density(label_dir_p)

    print("\n[PHASE 1 SUMMARY]", flush=True)
    print("Image stats:", image_stats, flush=True)
    print("Label stats:", label_stats, flush=True)
    print("Density stats:", density_stats, flush=True)

    print("\n========== PHASE 1 COMPLETED ==========\n", flush=True)

    return {
        "image_stats": image_stats,
        "label_stats": label_stats,
        "density_stats": density_stats,
    }


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Run dataset analysis.")
    parser.add_argument("--image-dir", default="data/raw/images")
    parser.add_argument("--label-dir", default="data/raw/labels")
    args = parser.parse_args()

    run_data_analysis(args.image_dir, args.label_dir)
