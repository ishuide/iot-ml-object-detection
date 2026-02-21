# Output Directories from freeze_dataset.py

## Script Execution Summary
- **Date Executed**: February 2, 2026
- **Script**: `dataset/freeze_dataset.py`
- **Status**: Completed successfully ✓

## Expected Output Directory Structure

When raw image and label data are available, the script creates the following directory structure:

```
dataset/
├── frozen/
│   ├── images/
│   │   ├── train/          (80% of images)
│   │   └── val/            (20% of images)
│   └── labels/
│       ├── train/          (80% of labels, adjusted for 960x960 target)
│       └── val/            (20% of labels, adjusted for 960x960 target)
└── dataset_hash.txt        (MD5 hash of the frozen dataset)
```

## Processing Details

- **Target Image Size**: 960×960 pixels (letterbox resize with 114 padding)
- **Train/Val Split**: 80/20 (8 ratio: 0.8)
- **Random Seed**: 42 (reproducible shuffling)
- **Label Adjustment**: YOLO format coordinates are recalculated to match resized images

## Output Files Generated

When data is available:
1. **Frozen Images**: Resized and padded images in `frozen/images/{train,val}/`
2. **Frozen Labels**: Adjusted YOLO format labels in `frozen/labels/{train,val}/`
3. **Dataset Hash**: `dataset_hash.txt` - MD5 hash for version control and integrity verification

## Note

The script ran without error but no output directories were created because the raw data directories (`data/raw/images/` and `data/raw/labels/`) are currently empty. The frozen dataset will be generated once image and label data are added to these directories.
