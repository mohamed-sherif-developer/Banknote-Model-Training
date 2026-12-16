# Model Training -- Banknote Authentication

**Author:** Mohamed Sherif Rashad  
**Module:** Model Training
**Project:** Banknote Authentication Using Machine Learning
**Algorithm:** Logistic Regression

## 1. Overview

This module is responsible for training a Machine Learning model for the
Banknote Authentication project using the Logistic Regression algorithm.

The purpose of this module is to train the model using the prepared
training dataset and make it ready for the prediction and evaluation
stages.

## 2. Algorithm Used

**Logistic Regression**

Logistic Regression is a supervised Machine Learning algorithm used for
classification tasks. It learns patterns from the input features and
predicts the corresponding class.

## 3. Implementation

The implementation uses the Scikit-learn library.

```python
from sklearn.linear_model import LogisticRegression
from data_preprocessing import prepare_data

def train_model():
    X_train, X_test, y_train, y_test = prepare_data()

    model = LogisticRegression()
    model.fit(X_train, y_train)

    return model, X_test, y_test


if __name__ == "__main__":
    model, X_test, y_test = train_model()

    print("Model Training Completed!")
    print("Model:", model)
```

## 4. Code Explanation

- `LogisticRegression()`: Initializes the classification model.
- `prepare_data()`: Retrieves the training and testing datasets.
- `model.fit(X_train, y_train)`: Trains the model using the training
  data.
- `return`: Returns the trained model along with the testing data for
  the next stages.

## 5. Input and Output

**Input:** - `X_train`: Training features. - `y_train`: Training target
labels. - `X_test`: Testing features. - `y_test`: Testing target labels.

**Output:** - A trained Logistic Regression model. - Testing features
and labels for prediction and evaluation.

## 6. Dependencies

- Python
- Scikit-learn
- Pandas

## 7. Related Project Modules

This module works with:

- `data_exploration.py`
- `data_preprocessing.py`
- `model_prediction.py`
- `model_evaluation.py`

## 8. Execution

Run the following command from the project directory:

```bash
python model_training.py
```

Expected output:

```text
Model Training Completed!
Model: LogisticRegression()
```

## 9. Conclusion

The Model Training module represents an essential stage of the Banknote
Authentication project. It uses Logistic Regression to learn from the
prepared dataset and provides a trained model for the prediction and
evaluation processes.
