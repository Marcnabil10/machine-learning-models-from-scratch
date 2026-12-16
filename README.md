# Machine Learning Models from Scratch

A hands-on supervised machine-learning project covering regression and classification. Core algorithms are implemented with **NumPy**, then selected results are validated against **scikit-learn**.

The repository contains two Jupyter Notebooks with from-scratch implementations, experiments, numerical checks, plots, model comparisons, and written interpretations.

## Project highlights

- **Data preparation:** reproducible train/validation/test splits, stratification, feature standardization, and bias handling.
- **Evaluation metrics:** MSE, RMSE, R², accuracy, confusion matrix, precision, recall, F1, and ROC/AUC.
- **Linear regression:** normal equation, batch gradient descent, mini-batch gradient descent, SGD, and ridge regression.
- **Logistic regression:** stable sigmoid and binary cross-entropy, L2 regularization, threshold selection, and decision-boundary analysis.
- **Softmax classifier:** numerically stable multiclass cross-entropy, mini-batch training, regularization, and error analysis.
- **Support vector machines:** linear hinge-loss optimization, multiclass hinge loss, kernel comparisons, C/γ tuning, cross-validation, and a simplified SMO implementation.
- **Framework comparisons:** checks against scikit-learn implementations to validate selected weights, objectives, and predictions.

## Assignment 3 — Classical Machine Learning & Neural Networks

The second notebook expands the project beyond regression and SVMs into decision trees, probabilistic classification, neural networks, ensemble learning, and convolutional neural networks.

| Part | Topics |
|---|---|
| A | Decision Trees, Entropy, Information Gain, pruning/complexity and feature importance |
| B | Categorical Naive Bayes on the Adult dataset |
| C | Neural Networks on MNIST, training and hyperparameter experiments |
| D | Custom Random Forest (Bagging) and AdaBoost (Boosting) |
| E | Convolutional Neural Networks (CNN) and comparison with a fully connected model |

The notebook includes data exploration, preprocessing, train/validation/test evaluation, confusion matrices, learning curves, and theoretical discussion.

### Assignment 3 datasets

- **Mushroom:** provide `agaricus-lepiota.data` in `data/` or `Part_A/data/`.
- **Titanic:** provide Kaggle's `train.csv` in the repository root.
- **Adult:** downloaded automatically from the UCI repository if local copies are not found.
- **MNIST:** downloaded automatically by `torchvision`.
- **Part E results:** `part_e_results.csv` is generated when the notebook runs.

See [data/README.md](data/README.md) for dataset setup.

## Assignment 2 datasets

All four Assignment 2 datasets are included with scikit-learn, so no manual dataset download is required.

| Dataset | Samples | Features | Task |
|---|---:|---:|---|
| Diabetes | 442 | 10 | Regression |
| Breast Cancer Wisconsin | 569 | 30 | Binary classification |
| Digits | 1,797 | 64 | Multiclass classification |
| Iris | 150 | 4 | Multiclass classification |

Each dataset is split into **60% training, 20% validation, and 20% test**. Classification splits are stratified, and the split uses a fixed random seed for reproducibility. Standardization statistics are fitted on training data only.

## Selected results

The following are representative results recorded in the notebook. They depend on the specified data split and training settings.

| Experiment | Result |
|---|---|
| Logistic regression on Breast Cancer | 97.37% test accuracy in the selected regularized run |
| Softmax on Digits | 95.28% test accuracy |
| RBF SVC on Digits | 98.51% mean 5-fold CV accuracy; 99.17% test accuracy after model selection |
| Linear SVM implementation vs. scikit-learn SVC | 100% test-prediction agreement at λ = 0.01 |
| Ridge regression with expanded Diabetes features | Test RMSE improved from 62.13 (unregularized) to 53.62 with λ = 0.1 |

The notebook also reports validation experiments, confusion matrices, per-class metrics, learning curves, coefficient paths, decision regions, and comparisons across hyperparameters.

## Repository structure

```text
machine-learning-models-from-scratch/
├── notebooks/
│   ├── machine_learning_models_from_scratch.ipynb.gz
│   └── assignment3_classical_ml_and_neural_networks.ipynb
├── data/
│   └── README.md
├── scripts/
│   └── extract_notebook.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/Marcnabil10/machine-learning-models-from-scratch.git
cd machine-learning-models-from-scratch
```

### 2. Create and activate a virtual environment

**Windows PowerShell**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Open the notebooks

To extract and open the Assignment 2 notebook:

```bash
python scripts/extract_notebook.py
jupyter notebook notebooks/machine_learning_models_from_scratch.ipynb
```

To open Assignment 3:

```bash
jupyter notebook notebooks/assignment3_classical_ml_and_neural_networks.ipynb
```

For Assignment 3, download the Mushroom and Titanic files described in `data/README.md`. Adult and MNIST are downloaded by the notebook when needed. Run notebook cells from top to bottom.

## Technologies

- Python
- NumPy
- pandas
- Matplotlib
- scikit-learn
- Jupyter Notebook
- PyTorch and torchvision (Assignment 3)

## Notes and limitations

- This is an educational/coursework project, not a production-ready machine-learning package.
- Some experiments implement algorithms directly with NumPy; kernel-based reference experiments also use scikit-learn.
- The Breast Cancer Wisconsin dataset is used only as a public machine-learning benchmark. These models are not medical diagnostic tools.
- Results should be interpreted in the context of the selected datasets, splits, and training settings.

## AI assistance

Selected explanations, code suggestions, and debugging steps received AI assistance during the coursework. Numerical checks, assertions, and comparisons with scikit-learn are included in the notebook to help verify the implementations.
