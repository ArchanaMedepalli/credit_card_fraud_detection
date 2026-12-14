import pandas as pd


def predict_transaction(
    transaction,
    feature_columns,
    scaler,
    model
):

    row = pd.DataFrame([transaction])

    if "Class" in row.columns:
        row = row.drop(columns=["Class"])

    row = row.reindex(
        columns=feature_columns,
        fill_value=0
    )

    row_scaled = scaler.transform(row)

    prediction = int(
        model.predict(row_scaled)[0]
    )

    probability = float(
        model.predict_proba(row_scaled)[0][1]
    )

    return {
        "is_fraud": prediction == 1,
        "probability": probability
    }
