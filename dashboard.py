import sys
import pandas as pd
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QLabel
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

# Load data
df = pd.read_csv("data/cleaned_data.csv")

# Latest date column
latest_date = df.columns[-1]

# Group by country
country_data = df.groupby("Country/Region")[latest_date].sum().sort_values(ascending=False).head(10)

class Dashboard(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("COVID-19 Pandemic Tracker")
        self.resize(900, 600)

        layout = QVBoxLayout()

        title = QLabel("Top 10 Countries by Confirmed Cases")
        layout.addWidget(title)

        fig = Figure(figsize=(8,5))
        self.canvas = FigureCanvas(fig)

        ax = fig.add_subplot(111)
        country_data.plot(kind="bar", ax=ax)
        ax.set_xlabel("Country")
        ax.set_ylabel("Confirmed Cases")
        ax.set_title("COVID-19 Cases")

        layout.addWidget(self.canvas)

        self.setLayout(layout)

app = QApplication(sys.argv)
window = Dashboard()
window.show()
sys.exit(app.exec_())