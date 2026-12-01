
import pandas as pd

from core.ml_engine import (
    train_model,
    save_model,
    load_model,
    predict_with_model
)

def test_model_training():
    data = pd.DataFrame({
        "temperature": [5, 7, 4, 9, 12, 10, 8, 15, 13, 17],
        "humidity": [70, 65, 80, 60, 55, 62, 68, 50, 57, 45],
        "sales": [120, 135, 110, 160, 190, 175, 150, 220, 205, 250]
    })

    model, mae, r2, X_test, y_test, predictions = train_model(data)

    assert model is not None
    assert mae >= 0
    assert len(predictions) == len(y_test)

def test_model_save_load_and_prediction(tmp_path):
    data = pd.DataFrame({
        "temperature": [5, 7, 4, 9, 12, 10, 8, 15, 13, 17],
        "humidity": [70, 65, 80, 60, 55, 62, 68, 50, 57, 45],
        "sales": [120, 135, 110, 160, 190, 175, 150, 220, 205, 250]
    })

    model, mae, r2, X_test, y_test, predictions = train_model(data)

    model_path = tmp_path / "test_model.pkl"

    save_model(model, model_path)

    loaded_model = load_model(model_path)

    new_data = pd.DataFrame({
        "temperature": [10, 15],
        "humidity": [60, 50]
    })

    result = predict_with_model(loaded_model, new_data)

    assert len(result) == 2
    assert model_path.exists()