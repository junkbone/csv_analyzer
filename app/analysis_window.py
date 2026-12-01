
from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QLabel,
    QTextEdit,
)

from core.data_analyzer import analyze_data


class AnalysisWindow(QMainWindow):
    def __init__(self, data):
        super().__init__()

        self.setWindowTitle("Анализ данных")
        self.setMinimumSize(700, 500)

        self.data = data

        self.create_interface()

    def create_interface(self):
        analysis = analyze_data(self.data)

        central_widget = QWidget()
        layout = QVBoxLayout()

        title = QLabel("Результаты анализа CSV")
        title.setStyleSheet(
            "font-size: 22px; font-weight: bold;"
        )

        result = QTextEdit()
        result.setReadOnly(True)

        text = f"""
ОБЩАЯ ИНФОРМАЦИЯ

Количество строк: {analysis['rows']}
Количество столбцов: {analysis['columns']}

ТИПЫ ДАННЫХ

"""

        for column, dtype in analysis["column_types"].items():
            text += f"{column}: {dtype}\n"

        text += "\nПРОПУЩЕННЫЕ ЗНАЧЕНИЯ\n\n"

        for column, missing in analysis["missing_values"].items():
            text += f"{column}: {missing}\n"

        text += "\nСТАТИСТИКА ЧИСЛОВЫХ СТОЛБЦОВ\n\n"

        for column, statistics in analysis[
            "numeric_statistics"
        ].items():
            text += f"\n{column}\n"

            for name, value in statistics.items():
                text += f"  {name}: {value:.2f}\n"

        result.setText(text)

        layout.addWidget(title)
        layout.addWidget(result)

        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)
