# Data Classification Using AI - Project 2

## Overview

This project was developed as part of the DecodeLabs Artificial Intelligence Internship Program. The objective of the project is to build a basic classification model using machine learning techniques and a small dataset.

The model is trained to identify and classify different types of Iris flowers based on their features.

---

## Objective

- Load and understand a dataset
- Split the dataset into training and testing sets
- Apply a classification algorithm
- Train the model
- Make predictions
- Evaluate model accuracy

---

## Technologies Used

- Python 3
- Scikit-learn (sklearn)

---

## Dataset

The project uses the built-in Iris Dataset available in Scikit-learn.

The dataset contains 150 flower samples belonging to three species:

- Setosa
- Versicolor
- Virginica

Each flower is described using four features:

- Sepal Length
- Sepal Width
- Petal Length
- Petal Width

---

## Machine Learning Algorithm

Decision Tree Classifier

A Decision Tree is a supervised machine learning algorithm used for classification tasks. It learns patterns from training data and predicts the class of new data.

---

## Project Workflow

1. Load the Iris dataset
2. Separate features and target labels
3. Split the dataset into training and testing sets
4. Create a Decision Tree Classifier
5. Train the model using training data
6. Make predictions on testing data
7. Evaluate model accuracy
8. Display sample predictions

---

## Results

Dataset Size: 150 Samples

Training Data: 120 Samples

Testing Data: 30 Samples

Model Accuracy: 100%

Sample Output:

```text
Actual: versicolor | Predicted: versicolor
Actual: setosa | Predicted: setosa
Actual: virginica | Predicted: virginica
```

---

## Concepts Learned

- Supervised Learning
- Classification
- Dataset Handling
- Model Training
- Model Testing
- Prediction
- Accuracy Evaluation

---

## How to Run

Install Scikit-learn:

```bash
pip install scikit-learn
```

Run the project:

```bash
python project2.py
```

---

## Project Structure

```text
Project2-Data-Classification/
│
├── project2.py
└── README.md
```

---

## Learning Outcome

Through this project, I learned how machine learning models are trained using labeled data, how datasets are divided into training and testing sets, and how classification algorithms can be used to make predictions on unseen data.

---

## Author

Zoha Irfan

Artificial Intelligence Intern

DecodeLabs Internship Program

Batch 2026
