from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QFrame, QHBoxLayout, QLabel, QLineEdit, QPushButton, QVBoxLayout, QWidget


class LoginPage(QWidget):
    def __init__(self, app):
        super().__init__()
        self.app = app

        outer = self.app.make_page_header(
            self.app.BANK_NAME,
            "Login to your account or create a new one."
        )

        center = QHBoxLayout()
        center.setSpacing(20)

        left_space = QWidget()
        right_space = QWidget()

        card = self.app.make_card()
        card.setFixedWidth(380)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(28, 28, 28, 28)
        layout.setSpacing(12)

        title = QLabel("Login")
        title.setObjectName("cardTitle")

        self.account_input = QLineEdit()
        self.account_input.setPlaceholderText("Account Number")

        self.pin_input = QLineEdit()
        self.pin_input.setPlaceholderText("PIN")
        self.pin_input.setEchoMode(QLineEdit.Password)

        login_button = QPushButton("Login")
        login_button.clicked.connect(self.login_account)

        signup_label = QLabel("No account yet?")
        signup_label.setObjectName("smallText")
        signup_label.setAlignment(Qt.AlignCenter)

        signup_button = QPushButton("Sign Up")
        signup_button.setObjectName("secondary")
        signup_button.clicked.connect(lambda: self.app.stack.setCurrentWidget(self.app.signup_page))

        layout.addWidget(title)
        layout.addWidget(self.account_input)
        layout.addWidget(self.pin_input)
        layout.addWidget(login_button)
        layout.addSpacing(8)
        layout.addWidget(signup_label)
        layout.addWidget(signup_button)
        layout.addStretch()

        center.addWidget(left_space, 1)
        center.addWidget(card, 0)
        center.addWidget(right_space, 1)

        outer.addLayout(center)
        self.setLayout(outer)

    def login_account(self):
        self.app.login_account(self.account_input.text().strip(), self.pin_input.text().strip())

    def clear_fields(self):
        self.account_input.clear()
        self.pin_input.clear()
