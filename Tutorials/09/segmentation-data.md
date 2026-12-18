# Tutorial 9 segmentation data

All 14 course masks are in [imgdb/gtruth](imgdb/gtruth). From this tutorial folder, run the accompanying [image preparation script](prepare_images.py) once before opening the notebook.

```sh
python prepare_images.py
```

The script downloads the approximately 22 MB Berkeley image archive and restores the 14 matching JPEGs under `imgdb/jpg/`. It checks each file against a [SHA-256 digest](image-hashes.json) from the course copy. The images and masks then have the layout required by `Tutorial9.ipynb`.

The Berkeley Segmentation Dataset includes Corel photographs and human segmentations. Berkeley distributes it for non-commercial research and educational use. D. Martin, C. Fowlkes, D. Tal and J. Malik, *A Database of Human Segmented Natural Images and its Application to Evaluating Segmentation Algorithms and Measuring Ecological Statistics*, ICCV 2001. [Dataset and terms](https://www2.eecs.berkeley.edu/Research/Projects/CS/vision/grouping/segbench/).
