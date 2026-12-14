from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from imblearn.over_sampling import SMOTE


def preprocess_data(df):

    data = df.copy()

    data = data.drop_duplicates()
    data = data.dropna()

    if "Class" not in data.columns:
        raise ValueError(
            "Dataset must contain a 'Class' column."
        )

    X = data.drop(columns=["Class"])
    y = data["Class"].astype(int)

    X = X.select_dtypes(include=["number"])

    feature_columns = list(X.columns)

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    scaler = StandardScaler()

    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    # SMOTE ONLY on training data
    smote = SMOTE(random_state=42)

    X_train, y_train = smote.fit_resample(
        X_train,
        y_train
    )

    return {
        "X_train": X_train,
        "X_test": X_test,
        "y_train": y_train,
        "y_test": y_test,
        "scaler": scaler,
        "feature_columns": feature_columns
    }
