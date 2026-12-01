
from PySide6.QtWidgets import (
    QMainWindow,
    QPushButton,
    QWidget,
    QFileDialog,
    QMessageBox,
    QVBoxLayout,
    QLabel,
    QTextEdit,
)

from core.ml_engine import train_model
from core.ml_engine import save_model

class ModelWindow(QMainWindow):
    def __init__(self, data):
        super().__init__()

        self.setWindowTitle("Результаты машинного обучения")
        self.setMinimumSize(700, 500)

        self.data = data

        self.create_interface()

    def create_interface(self):
        model, mae, r2, X_test, y_test, predictions = (
            train_model(self.data)
        )
        self.model = model
        self.predictions_df = X_test.copy()
        self.predictions_df["actual_sales"] = y_test
        self.predictions_df["predicted_sales"] = predictions
        central_widget = QWidget()
        layout = QVBoxLayout()

        title = QLabel("Результаты обучения ML-модели")
        title.setStyleSheet(
            "font-size: 22px; font-weight: bold;"
        )
        
        result = QTextEdit()
        result.setReadOnly(True)
        save_button = QPushButton("Сохранить ML-модель")
        save_button.clicked.connect(self.save_trained_model)
        export_button = QPushButton("Экспорт прогнозов в CSV")
        export_button.clicked.connect(self.export_predictions)
        text = f"""
        МОДЕЛЬ: Random Forest Regressor

        ИСПОЛЬЗУЕМЫЕ ПРИЗНАКИ:
        - Температура
        - Влажность

        ЦЕЛЕВАЯ ПЕРЕМЕННАЯ:
        - Продажи

        РЕЗУЛЬТАТЫ:

        MAE: {mae:.2f}
        R²: {r2:.4f}

        СРАВНЕНИЕ ПРОГНОЗОВ:

        """

        for actual, predicted in zip(y_test, predictions):
            text += (
                f"Фактические продажи: {actual:.2f} | "
                f"Прогноз: {predicted:.2f}\n"
            )

        result.setText(text)

        layout.addWidget(title)
        layout.addWidget(result)
        layout.addWidget(save_button)
        layout.addWidget(export_button)
        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)

    def save_trained_model(self):
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Сохранить ML-модель",
            "sales_model.pkl",
            "Model files (*.pkl)"
        )

        if file_path:
            try:
                save_model(self.model, file_path)

                QMessageBox.information(
                    self,
                    "Успех",
                    "Модель успешно сохранена!"
                )

            except Exception as error:
                QMessageBox.critical(
                    self,
                    "Ошибка",
                    str(error)
                )

    def export_predictions(self):
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Экспорт прогнозов",
            "predictions.csv",
            "CSV files (*.csv)"
        )

        if not file_path:
            return

        try:
            self.predictions_df.to_csv(
                file_path,
                index=False,
                encoding="utf-8-sig"
            )

            QMessageBox.information(
                self,
                "Успех",
                "Прогнозы успешно экспортированы!"
            )

        except Exception as error:
            QMessageBox.critical(
                self,
                "Ошибка экспорта",
                str(error)
            )