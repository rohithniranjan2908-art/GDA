# Gaussian Discriminant Analysis (GDA)

This project demonstrates the implementation of **Gaussian Discriminant Analysis (GDA)** with an implementation using **scikit-learn's Linear Discriminant Analysis (LDA)**.

## Project Overview

Gaussian Discriminant Analysis is a **generative learning algorithm** used for classification. It assumes that the input features for each class follow a multivariate Gaussian distribution with a shared covariance matrix.

The project includes:

* GDA implementation using scikit-learn (Linear Discriminant Analysis)
* Prediction on new samples
* Diabetes dataset example

---

## Concepts Covered

* Generative Learning Algorithms
* Bayes' Rule
* Gaussian Distribution
* Multivariate Gaussian Distribution
* Maximum Likelihood Estimation (MLE)
* Mean Vector
* Shared Covariance Matrix
* Mahalanobis Distance
* Posterior Probability
* Decision Boundary

---

## Technologies Used

* Python
* NumPy
* Pandas
* scikit-learn

---

## Dataset

This project uses the **Pima Indians Diabetes Dataset** (`diabetes.csv`) for binary classification.

Features include:

* Pregnancies
* Glucose
* Blood Pressure
* Skin Thickness
* Insulin
* BMI
* Diabetes Pedigree Function
* Age

Target:

* 0 → Non-diabetic
* 1 → Diabetic

---

## Files
* `gda_sklearn.py` — Implementation using scikit-learn's `LinearDiscriminantAnalysis`.
* `diabetes.csv` — Dataset used for training and prediction.

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

---

## Run

From Scratch

```bash
python gda_from_scratch.py
```

Using scikit-learn

```bash
python gda_sklearn.py
```

---

## Learning Outcomes

This project helped reinforce the following concepts:

* Understanding generative learning algorithms
* Computing class priors, mean vectors, and covariance matrices
* Applying Bayes' Rule for prediction
* Comparing a manual implementation with scikit-learn

---

## Author

Rohith Niranjan
