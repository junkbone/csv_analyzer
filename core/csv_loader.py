
import pandas as pd


def load_csv(file_path):
    try:
        data = pd.read_csv(file_path)
        return data
    except Exception as error:
        raise ValueError(f"Ошибка загрузки CSV: {error}")
