
from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QFileDialog,
    QMessageBox,
)
from PySide6.QtCore import Qt

from core.csv_loader import load_csv
from core.ml_engine import load_model, predict_with_model
from app.data_window import DataWindow
from app.analysis_window import AnalysisWindow
from app.plot_window import PlotWindow
from app.model_window import ModelWindow
from app.prediction_window import PredictionWindow

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("CSV ML Analyzer")
        self.setMinimumSize(800, 500)

        self.current_file = None
        self.data = None
        self.data_window = None

        self.create_interface()

    def create_interface(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        layout = QVBoxLayout()
        central_widget.setLayout(layout)

        title = QLabel("CSV ML Analyzer")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet(
            "font-size: 28px; font-weight: bold; padding: 20px;"
        )

        description = QLabel(
            "Приложение для анализа CSV-данных и машинного обучения"
        )
        description.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.file_label = QLabel("Файл не выбран")
        self.file_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        load_button = QPushButton("Загрузить CSV")
        load_button.clicked.connect(self.load_csv)

        analysis_button = QPushButton("Анализ данных")
        analysis_button.clicked.connect(self.show_analysis)

        model_button = QPushButton("Обучение ML-модели")
        model_button.clicked.connect(self.show_model)
        plot_button = QPushButton("График продаж")
        plot_button.clicked.connect(self.show_plot)
        saved_model_button = QPushButton(
            "Прогноз с сохранённой ML-моделью"
        )

        saved_model_button.clicked.connect(
            self.show_saved_model_prediction
        )

        layout.addWidget(plot_button)
        layout.addWidget(title)
        layout.addWidget(description)
        layout.addSpacing(20)
        layout.addWidget(self.file_label)
        layout.addWidget(load_button)
        layout.addWidget(analysis_button)
        layout.addWidget(model_button)
        layout.addWidget(saved_model_button)

        self.statusBar().showMessage("Приложение готово к работе")

    def load_csv(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Выберите CSV-файл",
            "",
            "CSV files (*.csv)"
        )

        if file_path:
            try:
                self.data = load_csv(file_path)
                self.current_file = file_path

                self.file_label.setText(file_path)

                self.data_window = DataWindow(self.data)
                self.data_window.show()

                self.statusBar().showMessage(
                    f"Загружено строк: {len(self.data)}"
                )

            except ValueError as error:
                QMessageBox.critical(
                    self,
                    "Ошибка загрузки",
                    str(error)
                )

    def show_analysis(self):
        if self.data is None:
            QMessageBox.warning(
                self,
                "Внимание",
                "Сначала загрузите CSV-файл."
            )
            return

        self.analysis_window = AnalysisWindow(self.data)
        self.analysis_window.show()

        QMessageBox.information(
            self,
            "Анализ данных",
            "Модуль анализа будет реализован следующим шагом."
        )

    def show_model(self):
        if self.data is None:
            QMessageBox.warning(
                self,
                "Внимание",
                "Сначала загрузите CSV-файл."
            )
            return

        required_columns = ["temperature", "humidity", "sales"]

        missing_columns = [
            column for column in required_columns
            if column not in self.data.columns
        ]

        if missing_columns:
            QMessageBox.warning(
                self,
                "Ошибка",
                f"В CSV отсутствуют столбцы: {missing_columns}"
            )
            return

        try:
            self.model_window = ModelWindow(self.data)
            self.model_window.show()

        except Exception as error:
            QMessageBox.critical(
                self,
                "Ошибка обучения",
                str(error)
            )

    def show_plot(self):
        print("Кнопка графика нажата!")

        if self.data is None:
            print("CSV не загружен!")
            QMessageBox.warning(
                self,
                "Внимание",
                "Сначала загрузите CSV-файл."
            )
            return

        print("Данные загружены!")
        print(self.data.head())

        if "sales" not in self.data.columns:
            QMessageBox.warning(
                self,
                "Ошибка",
                "В CSV отсутствует столбец sales."
            )
            return

        self.plot_window = PlotWindow(self.data)
        self.plot_window.show()
        self.plot_window.raise_()
        self.plot_window.activateWindow()

        print("Окно графика создано!")

    def show_saved_model_prediction(self):
        if self.data is None:
            QMessageBox.warning(
                self,
                "Внимание",
                "Сначала загрузите CSV-файл."
            )
            return

        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Выберите сохранённую модель",
            "models",
            "Model files (*.pkl)"
        )

        if not file_path:
            return

        try:
            model = load_model(file_path)

            predictions = predict_with_model(
                model,
                self.data
            )

            self.prediction_window = PredictionWindow(
                self.data,
                predictions
            )

            self.prediction_window.show()

        except Exception as error:
            QMessageBox.critical(
                self,
                "Ошибка прогнозирования",
                str(error)
            )