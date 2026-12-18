# Olivetti face data

Run the loading cell in `Tutorial8.ipynb` with an internet connection on the first run. Scikit-learn downloads the dataset into this directory and reuses its cache on subsequent runs.

```python
from sklearn.datasets import fetch_olivetti_faces

faces = fetch_olivetti_faces(data_home="./")
print(faces.images.shape)   # (400, 64, 64)
```

The dataset contains ten photographs of each of 40 people. The 64 × 64 images used by scikit-learn are its preprocessed version of the Database of Faces. Image credit: AT&T Laboratories Cambridge. [Database of Faces archive](https://www.cl.cam.ac.uk/research/dtg/attarchive/facedatabase.html) · [scikit-learn data loader](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.fetch_olivetti_faces.html).
