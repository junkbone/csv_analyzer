
from PySide6.QtWidgets import (
    QMainWindow,
    QTableWidget,
    QTableWidgetItem,
)


class DataWindow(QMainWindow):
    def __init__(self, data):
        super().__init__()

        self.setWindowTitle("Просмотр CSV-данных")
        self.setMinimumSize(900, 600)

        self.data = data

        self.create_table()

    def create_table(self):
        table = QTableWidget()

        table.setRowCount(len(self.data))
        table.setColumnCount(len(self.data.columns))

        table.setHorizontalHeaderLabels(
            [str(column) for column in self.data.columns]
        )

        for row in range(len(self.data)):
            for column in range(len(self.data.columns)):
                value = str(self.data.iloc[row, column])
                item = QTableWidgetItem(value)
                table.setItem(row, column, item)

        table.resizeColumnsToContents()
        self.setCentralWidget(table)
