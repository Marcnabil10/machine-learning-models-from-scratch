# Assignment 3 datasets

The notebook uses public datasets. Keep the dataset files out of Git unless you have checked their redistribution terms.

## Required local files

1. **Mushroom dataset** — download the UCI Mushroom dataset and place `agaricus-lepiota.data` in either:
   - `data/agaricus-lepiota.data`, or
   - `Part_A/data/agaricus-lepiota.data`

   Dataset page: https://archive.ics.uci.edu/dataset/73/mushroom

2. **Titanic dataset** — download `train.csv` from the Kaggle Titanic competition and place it in the repository root (next to this README's parent folder).

   Dataset page: https://www.kaggle.com/competitions/titanic/data

## Downloaded automatically by the notebook

- **Adult Census Income:** the notebook downloads `adult.data` and `adult.test` from UCI if local copies are not available.
- **MNIST:** `torchvision.datasets.MNIST` downloads the train and test sets when first used.

## Generated output

- `part_e_results.csv` is created by the CNN comparison section when the notebook is run.
