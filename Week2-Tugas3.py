import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QCheckBox, QPushButton, QGridLayout, QMessageBox
)
from PyQt6.QtCore import Qt

class LoginApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Form Login")
        self.setFixedSize(300, 200)

        # set widget
        self.label_user = QLabel("Username:")
        self.edit_user = QLineEdit()

        self.label_pass = QLabel("Password:")
        self.edit_pass = QLineEdit()
        self.edit_pass.setEchoMode(QLineEdit.EchoMode.Password)

        self.chk_show = QCheckBox("Tampilkan Password")
        self.btn_login = QPushButton("Login")
        self.btn_reset = QPushButton("Reset")
        self.label_message = QLabel("")
        self.label_message.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Menghubungkan
        self.chk_show.stateChanged.connect(self.toggle_password)
        self.btn_login.clicked.connect(self.login)
        self.btn_reset.clicked.connect(self.reset_form)

        # ayout
        layout = QGridLayout()
        layout.addWidget(self.label_user, 0, 0)
        layout.addWidget(self.edit_user, 0, 1)
        layout.addWidget(self.label_pass, 1, 0)
        layout.addWidget(self.edit_pass, 1, 1)
        layout.addWidget(self.chk_show, 2, 0, 1, 2)
        layout.addWidget(self.btn_login, 3, 0)
        layout.addWidget(self.btn_reset, 3, 1)
        layout.addWidget(self.label_message, 4, 0, 1, 2)

        self.setLayout(layout)

    def toggle_password(self):
        if self.chk_show.isChecked():
            self.edit_pass.setEchoMode(QLineEdit.EchoMode.Normal)
        else:
            self.edit_pass.setEchoMode(QLineEdit.EchoMode.Password)

    def login(self):
        username = self.edit_user.text()
        password = self.edit_pass.text()

        if username == "admin" and password == "123":
            self.label_message.setText("Login Sukses!")
            self.label_message.setStyleSheet("color: green;")
            QMessageBox.information(self, "Sukses", "Selamat datang, admin!")
        else:
            self.label_message.setText("Login Gagal! Username atau password salah.")
            self.label_message.setStyleSheet("color: red;")
            QMessageBox.critical(self, "Gagal", "Username atau password salah.")

    def reset_form(self):
        self.edit_user.clear()
        self.edit_pass.clear()
        self.chk_show.setChecked(False)
        self.edit_pass.setEchoMode(QLineEdit.EchoMode.Password)
        self.label_message.clear()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = LoginApp()
    window.show()
    sys.exit(app.exec())