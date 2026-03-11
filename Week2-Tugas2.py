import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QVBoxLayout, QHBoxLayout, QMessageBox
)

class KonversiSuhuApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Konversi Suhu Celsius")
        self.setFixedSize(350, 200)

        # Widget
        self.label_input = QLabel("Masukkan suhu Celsius:")
        self.edit_celsius = QLineEdit()
        self.edit_celsius.setPlaceholderText("Contoh: 10")

        self.btn_fahrenheit = QPushButton("Fahrenheit")
        self.btn_kelvin = QPushButton("Kelvin")
        self.btn_reamur = QPushButton("Reamur")
        self.label_hasil = QLabel("Hasil akan tampil di sini")
        self.label_hasil.setStyleSheet("color: white;")

        # Menhubungkan
        self.btn_fahrenheit.clicked.connect(self.konversi_fahrenheit)
        self.btn_kelvin.clicked.connect(self.konversi_kelvin)
        self.btn_reamur.clicked.connect(self.konversi_reamur)

        # ayout
        vbox = QVBoxLayout()
        vbox.addWidget(self.label_input)
        vbox.addWidget(self.edit_celsius)

        hbox = QHBoxLayout()
        hbox.addWidget(self.btn_fahrenheit)
        hbox.addWidget(self.btn_kelvin)
        hbox.addWidget(self.btn_reamur)
        vbox.addLayout(hbox)

        vbox.addWidget(self.label_hasil)
        self.setLayout(vbox)

    def get_celsius(self):
        try:
            c = float(self.edit_celsius.text())
            return c
        except ValueError:
            QMessageBox.critical(self, "Error", "Input harus berupa angka!")
            return None

    def konversi_fahrenheit(self):
        c = self.get_celsius()
        if c is not None:
            f = (c * 9/5) + 32
            self.label_hasil.setText(f"{c:.2f}°C = {f:.2f}°F")

    def konversi_kelvin(self):
        c = self.get_celsius()
        if c is not None:
            k = c + 273.15
            self.label_hasil.setText(f"{c:.2f}°C = {k:.2f} K")

    def konversi_reamur(self):
        c = self.get_celsius()
        if c is not None:
            r = c * 4/5
            self.label_hasil.setText(f"{c:.2f}°C = {r:.2f}°R")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = KonversiSuhuApp()
    window.show()
    sys.exit(app.exec())