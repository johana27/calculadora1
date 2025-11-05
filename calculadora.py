from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QLineEdit, QGridLayout, QHBoxLayout
from PyQt5.QtGui import QIcon
import sys

app = QApplication(sys.argv)


class Calculator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Calculadora")
        self.setStyleSheet("background-color:#ffe8f6;")
        self.setWindowIcon(QIcon("calc.png"))
        self.resize(100, 100)
        self.welcome = QLabel("CASIO")
        self.welcome.setStyleSheet("font-size:20px; font:bold;")
        self.insert_num1 = QLabel("Inserte numero: ")
        self.num1 = QLineEdit("")
        self.num1.setStyleSheet("background-color:white;")
        self.insert_num2 = QLabel("Inserte numero")
        self.num2 = QLineEdit("")
        self.num2.setStyleSheet("background-color:white;")
        self.operation = QLabel("Elija operacion:")
        self.sum = QPushButton("+")
        self.sum.setStyleSheet(
            "background-color: #fcc5e7; color: #e61295; font: bold 25px ; padding: 10px 20px; border-radius:10px")
        self.sum.clicked.connect(self.suma)
        self.minus = QPushButton("-")
        self.minus.setStyleSheet(
            "background-color: #fcc5e7; color: #e61295; font: bold 25px ; padding: 10px 20px; border-radius:10px")
        self.minus.clicked.connect(self.menos)
        self.times = QPushButton("*")
        self.times.setStyleSheet(
            "background-color: #fcc5e7; color: #e61295; font: bold 25px ; padding: 10px 20px; border-radius:10px")
        self.times.clicked.connect(self.multiplicar)
        self.division = QPushButton("/")
        self.division.setStyleSheet(
            "background-color: #fcc5e7; color: #e61295; font: bold 25px ; padding: 10px 20px; border-radius:10px")
        self.division.clicked.connect(self.div)
        self.result = QLabel("Resultado")
        self.r = QLabel("")
        self.r.setStyleSheet("background-color:white;")

        main_layout = QGridLayout()
        btns = QHBoxLayout()

        # buttons
        btns.addWidget(self.sum)
        btns.addWidget(self.minus)
        btns.addWidget(self.times)
        btns.addWidget(self.division)

        # layout display
        main_layout.addWidget(self.welcome, 0, 0)
        main_layout.addWidget(self.insert_num1, 1, 0)
        main_layout.addWidget(self.num1, 2, 0)
        main_layout.addWidget(self.insert_num2, 3, 0)
        main_layout.addWidget(self.num2, 4, 0)
        main_layout.addWidget(self.operation, 5, 0)
        main_layout.addLayout(btns, 6, 0)
        main_layout.addWidget(self.result, 7, 0)
        main_layout.addWidget(self.r, 8, 0)
        self.setLayout(main_layout)

    def suma(self):
        try:
            n1 = float(self.num1.text())
            n2 = float(self.num2.text())
            s = n1 + n2
            self.r.setText(str(s))
        except:
            self.r.setText("Invalid input")

    def menos(self):
        try:
            n1 = float(self.num1.text())
            n2 = float(self.num2.text())
            m = n1 - n2
            self.r.setText(str(m))
        except:
            self.r.setText("Invalid input")

    def multiplicar(self):
        try:
            n1 = float(self.num1.text())
            n2 = float(self.num2.text())
            m = n1 * n2
            self.r.setText(str(m))
        except:
            self.r.setText("Invalid input")

    def div(self):
        try:
            n1 = float(self.num1.text())
            n2 = float(self.num2.text())
            d = n1 / n2
            self.r.setText(str(d))
        except:
            self.r.setText("Invalid input")


window = Calculator()
window.show()
sys.exit(app.exec_())
