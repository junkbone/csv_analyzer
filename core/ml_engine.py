import joblib
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score


def train_model(data):
    features = ["temperature", "humidity"]
    target = "sales"

    X = data[features]
    y = data[target]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    model = RandomForestRegressor(
        n_estimators=100,
        random_state=42
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    mae = mean_absolute_error(y_test, predictions)
    r2 = r2_score(y_test, predictions)

    return model, mae, r2, X_test, y_test, predictions

def save_model(model, file_path):
    joblib.dump(model, file_path)


def load_model(file_path):
    return joblib.load(file_path)

def predict_with_model(model, data):
    features = ["temperature", "humidity"]

    missing_columns = [
        column for column in features
        if column not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            f"В CSV отсутствуют столбцы: {missing_columns}"
        )

    predictions = model.predict(data[features])

    return predictions