# Banknote Authentication Using Machine Learning

## Project Overview

This project uses Machine Learning to classify banknotes based on numerical features extracted from banknote images.

The project applies the Logistic Regression algorithm to train a classification model and evaluate its performance.

## Repository Scope

This repository contains the **Model Training** module of the Banknote Authentication project.

It is maintained as an individual contribution within a larger team project consisting of five modules:

1. Data Exploration
2. Data Preprocessing
3. Model Training
4. Model Prediction
5. Model Evaluation

Each team member is responsible for uploading and explaining their assigned module in their own GitHub repository.

**This repository focuses specifically on Model Training using Logistic Regression.**

## Dataset Description

- Dataset Name: Banknote Authentication
- Total Samples: 1372
- Input Features: 4
- Target Column: `class`
- Missing Values: 0

### Dataset Features

- `variance`
- `skewness`
- `curtosis`
- `entropy`

## Machine Learning Model

**Algorithm:** Logistic Regression

Logistic Regression is a supervised Machine Learning algorithm used for classification tasks.

It learns patterns from the training data and predicts the corresponding target classes.

## Project Methodology

The complete project consists of the following stages:

1. Data Exploration
2. Data Preprocessing
3. Model Training
4. Model Prediction
5. Model Evaluation

## Dataset Splitting

The dataset was divided into:

- Training Data: 80%
- Testing Data: 20%

The split was performed using `train_test_split` with `random_state=42`.

## Model Training

The Model Training module performs the following tasks:

1. Imports the Logistic Regression algorithm.
2. Retrieves the prepared training and testing data.
3. Initializes the Logistic Regression model.
4. Trains the model using `X_train` and `y_train`.
5. Returns the trained model for the prediction stage.

## Project Results

The model achieved the following results:

- Accuracy: 98.55%
- Correct Predictions: 271
- Incorrect Predictions: 4
- Testing Samples: 275

## Repository Files

- `model_training.py`: Implements the Logistic Regression model training process.
- `MODEL_TRAINING.md`: Provides detailed documentation of the Model Training module.
- `README.md`: Provides an overview of the project and this repository.

## Requirements

- Python 3
- Pandas
- Scikit-learn

## Team Members

1. Mohamed Sherif Rashad
2. Mohamed Mahmoud Mohamed
3. Mohamed Nasser
4. Mohamed Atef
5. Mohamed Mostafa

## Conclusion

This repository represents the Model Training contribution to the Banknote Authentication project.

The Logistic Regression model was successfully trained using the prepared dataset and achieved an accuracy of approximately 98.55% on the testing data.
