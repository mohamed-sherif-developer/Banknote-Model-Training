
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
