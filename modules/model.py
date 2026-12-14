from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)


def train_model(X_train, y_train):

    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        n_jobs=-1
    )

    model.fit(X_train, y_train)

    return model


def get_metrics(model, X_test, y_test):

    prediction = model.predict(X_test)

    return {
        "accuracy": accuracy_score(
            y_test, prediction
        ),
        "precision": precision_score(
            y_test, prediction,
            zero_division=0
        ),
        "recall": recall_score(
            y_test, prediction,
            zero_division=0
        ),
        "f1": f1_score(
            y_test, prediction,
            zero_division=0
        )
    }
