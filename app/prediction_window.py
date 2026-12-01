
from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QLabel,
    QTextEdit,
    QPushButton,
    QFileDialog,
    QMessageBox,
)

import pandas as pd


class PredictionWindow(QMainWindow):
    def __init__(self, data, predictions):
        super().__init__()

        self.setWindowTitle("Прогноз продаж")
        self.setMinimumSize(700, 500)

        self.results = data[["temperature", "humidity"]].copy()
        self.results["predicted_sales"] = predictions

        self.create_interface()

    def create_interface(self):
        central_widget = QWidget()
        layout = QVBoxLayout()

        title = QLabel("Прогноз продаж с помощью сохранённой модели")
        title.setStyleSheet(
            "font-size: 20px; font-weight: bold;"
        )

        output = QTextEdit()
        output.setReadOnly(True)

        text = ""

        for index, row in self.results.iterrows():
            text += (
                f"Запись {index + 1}\n"
                f"Температура: {row['temperature']}\n"
                f"Влажность: {row['humidity']}\n"
                f"Прогноз продаж: {row['predicted_sales']:.2f}\n\n"
            )

        output.setText(text)

        export_button = QPushButton("Экспортировать прогнозы")
        export_button.clicked.connect(self.export_results)

        layout.addWidget(title)
        layout.addWidget(output)
        layout.addWidget(export_button)

        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)

    def export_results(self):
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Сохранить прогнозы",
            "saved_model_predictions.csv",
            "CSV files (*.csv)"
        )

        if not file_path:
            return

        try:
            self.results.to_csv(
                file_path,
                index=False,
                encoding="utf-8-sig"
            )

            QMessageBox.information(
                self,
                "Успех",
                "Прогнозы успешно сохранены!"
            )

        except Exception as error:
            QMessageBox.critical(
                self,
                "Ошибка",
                str(error)
            )
