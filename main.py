# main.py

from system.gpu_check import gpu_check
from system.env_check import environment_check
from data_analysis.report import run_data_analysis
from dataset.freeze_dataset import freeze_dataset

def run_phase_0():
    print("\n========== PHASE 0: SYSTEM VALIDATION ==========", flush=True)
    env_info = environment_check()
    gpu_info = gpu_check()
    print("========== PHASE 0 COMPLETED SUCCESSFULLY ==========\n", flush=True)
    return env_info, gpu_info


def run_phase_1():
    # Raw dataset paths (NOT frozen yet)
    image_dir = "data/raw/images"
    label_dir = "data/raw/labels"

    return run_data_analysis(image_dir, label_dir)

def run_phase_2():
    raw_img_dir = "data/raw/images"
    raw_label_dir = "data/raw/labels"
    frozen_root = "data/frozen_dataset"

    freeze_dataset(raw_img_dir, raw_label_dir, frozen_root)
    
def main():
    run_phase_0()
    run_phase_1()
    run_phase_2()
    print("Run complete.", flush=True)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        import sys
        import traceback

        traceback.print_exc()
        sys.exit(1)
