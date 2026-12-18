# Tutorial 7 cake images

The tutorial uses 800 Food-101 images across eight dessert categories. The exact class names, image IDs, and archive order are in [cakes-files.txt](cakes-files.txt). This preserves the class order used by the notebook's montage and seeded splits.

Download and unpack the [Food-101 dataset from ETH Zürich](https://data.vision.ee.ethz.ch/cvl/datasets_extra/food-101/). Run this command from the tutorial folder, replacing the argument with your unpacked images directory.

```sh
python prepare_cakes.py /path/to/food-101/images
```

The [preparation script](prepare_cakes.py) builds `cakes.zip` beside the notebook. Alternatively, use the course ZIP directly. Food-101 credits the Foodspotting photographers and limits use beyond scientific fair use. [Dataset terms](https://huggingface.co/datasets/ethz/food101#licensing-information).

L. Bossard, M. Guillaumin and L. Van Gool. *Food-101 – Mining Discriminative Components with Random Forests*. ECCV, 2014.
