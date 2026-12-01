
from PySide6.QtWidgets import QMainWindow
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg

from core.visualizer import create_sales_plot


class PlotWindow(QMainWindow):
    def __init__(self, data):
        super().__init__()

        self.setWindowTitle("График продаж")
        self.setMinimumSize(900, 600)

        figure = create_sales_plot(data)

        canvas = FigureCanvasQTAgg(figure)

        self.setCentralWidget(canvas)
