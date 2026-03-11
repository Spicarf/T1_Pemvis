import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QComboBox, QPushButton, QGridLayout, QMessageBox
)
from PyQt6.QtCore import Qt

class BiodataApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Form Biodata Mahasiswa")
        self.setFixedSize(400, 250)

        # widget
        self.label_nim = QLabel("NIM:")
        self.edit_nim = QLineEdit()
        self.edit_nim.setPlaceholderText("Masukkan NIM")

        self.label_kelas = QLabel("Kelas:")
        self.edit_kelas = QLineEdit()
        self.edit_kelas.setPlaceholderText("Contoh: TI-2A")

        self.label_gender = QLabel("Jenis Kelamin:")
        self.combo_gender = QComboBox()
        self.combo_gender.addItems(["Laki-laki", "Perempuan"])

        self.btn_tampil = QPushButton("Tampilkan")
        self.btn_reset = QPushButton("Reset")
        self.label_hasil = QLabel("")
        self.label_hasil.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_hasil.setStyleSheet("color: white;")

        # Hubungkan tombol dengan fungsi
        self.btn_tampil.clicked.connect(self.tampilkan_data)
        self.btn_reset.clicked.connect(self.reset_form)

        # layout
        layout = QGridLayout()
        layout.addWidget(self.label_nim, 0, 0)
        layout.addWidget(self.edit_nim, 0, 1)
        layout.addWidget(self.label_kelas, 1, 0)
        layout.addWidget(self.edit_kelas, 1, 1)
        layout.addWidget(self.label_gender, 2, 0)
        layout.addWidget(self.combo_gender, 2, 1)
        layout.addWidget(self.btn_tampil, 3, 0)
        layout.addWidget(self.btn_reset, 3, 1)
        layout.addWidget(self.label_hasil, 4, 0, 1, 2)

        self.setLayout(layout)

    def tampilkan_data(self):
        nim = self.edit_nim.text().strip()
        kelas = self.edit_kelas.text().strip()
        gender = self.combo_gender.currentText()

        # Validasi
        if not nim:
            QMessageBox.critical(self, "Error", "NIM harus diisi!")
            return
        if not kelas:
            QMessageBox.critical(self, "Error", "Kelas harus diisi!")
            return
        if not gender:
            QMessageBox.critical(self, "Error", "Jenis kelamin harus dipilih!")
            return

        # Menampilkan data
        self.label_hasil.setText(f"NIM: {nim}\nKelas: {kelas}\nJenis Kelamin: {gender}")

    def reset_form(self):
        self.edit_nim.clear()
        self.edit_kelas.clear()
        self.combo_gender.setCurrentIndex(-1)
        self.label_hasil.clear()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = BiodataApp()
    window.show()
    sys.exit(app.exec())