from datetime import date

from PyQt5.QtWidgets import QComboBox, QDateEdit, QFormLayout, QLabel, QLineEdit, QPushButton, QSpinBox, QHBoxLayout, QWidget


class SignupPage(QWidget):
    def __init__(self, app):
        super().__init__()
        self.app = app

        outer = self.app.make_page_header(
            self.app.BANK_NAME,
            "Create a simple and secure bank account."
        )

        center = QHBoxLayout()
        center.setSpacing(20)

        left_space = QWidget()
        right_space = QWidget()

        card = self.app.make_card()
        card.setFixedWidth(500)

        form = QFormLayout(card)
        form.setContentsMargins(28, 28, 28, 28)
        form.setSpacing(12)

        title = QLabel("Sign Up")
        title.setObjectName("cardTitle")
        form.addRow(title)

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Full Name")

        self.birth_input = QDateEdit()
        self.birth_input.setCalendarPopup(True)
        self.birth_input.setDate(date(2000, 1, 1))

        self.contact_input = QLineEdit()
        self.contact_input.setPlaceholderText("Contact Number")

        self.address_input = QLineEdit()
        self.address_input.setPlaceholderText("Address")

        self.account_type_input = QComboBox()
        self.account_type_input.addItems(["Savings Account", "Current Account"])

        self.initial_input = QSpinBox()
        self.initial_input.setRange(0, 10000000)
        self.initial_input.setSingleStep(100)
        self.initial_input.setPrefix("₱")

        self.pin_input = QLineEdit()
        self.pin_input.setPlaceholderText("6-digit PIN")
        self.pin_input.setMaxLength(6)
        self.pin_input.setEchoMode(QLineEdit.Password)
        
        self.gender_input = QComboBox()
        self.gender_input.addItems(["M", "F", "Other"])

        form.addRow("Name", self.name_input)
        form.addRow("Date of Birth", self.birth_input)
        form.addRow("Contact Number", self.contact_input)
        form.addRow("Address", self.address_input)
        form.addRow("Account Type", self.account_type_input)
        form.addRow("Initial Deposit", self.initial_input)
        form.addRow("PIN", self.pin_input)
        form.addRow("Gender", self.gender_input)

        button_row = QHBoxLayout()

        create_button = QPushButton("Create Account")
        create_button.clicked.connect(self.create_account)

        back_button = QPushButton("Back to Login")
        back_button.setObjectName("secondary")
        back_button.clicked.connect(lambda: self.app.stack.setCurrentWidget(self.app.login_page))

        button_row.addWidget(create_button)
        button_row.addWidget(back_button)

        form.addRow(button_row)

        center.addWidget(left_space, 1)
        center.addWidget(card, 0)
        center.addWidget(right_space, 1)

        outer.addLayout(center)
        self.setLayout(outer)

    def create_account(self):
        self.app.create_account(
            self.name_input.text().strip(),
            self.birth_input.date().toPyDate(),
            self.contact_input.text().strip(),
            self.address_input.text().strip(),
            self.account_type_input.currentText(),
            float(self.initial_input.value()),
            self.pin_input.text().strip(),
            self.gender_input.currentText()
        )

    def clear_fields(self):
        self.name_input.clear()
        self.contact_input.clear()
        self.address_input.clear()
        self.pin_input.clear()
        self.initial_input.setValue(0)
