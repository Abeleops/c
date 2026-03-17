from PyQt5.QtWidgets import QFormLayout, QLabel, QPushButton, QSpinBox, QHBoxLayout, QWidget


class WithdrawPage(QWidget):
    def __init__(self, app):
        super().__init__()
        self.app = app

        outer = self.app.make_page_header(self.app.BANK_NAME, "Withdrawal page")

        center = QHBoxLayout()
        center.setSpacing(20)

        left_space = QWidget()
        right_space = QWidget()

        card = self.app.make_card()
        card.setFixedWidth(430)

        layout = QFormLayout(card)
        layout.setContentsMargins(28, 28, 28, 28)
        layout.setSpacing(12)

        title = QLabel("Withdraw Funds")
        title.setObjectName("cardTitle")
        layout.addRow(title)

        self.balance_label = QLabel("₱0.00")
        self.balance_label.setObjectName("bigBalance")

        self.rule_label = QLabel("Minimum withdrawal: ₱0.00")
        self.rule_label.setObjectName("smallText")

        self.amount_input = QSpinBox()
        self.amount_input.setRange(0, 10000000)
        self.amount_input.setSingleStep(100)
        self.amount_input.setPrefix("₱")

        layout.addRow("Balance", self.balance_label)
        layout.addRow("", self.rule_label)
        layout.addRow("Amount", self.amount_input)

        buttons = QHBoxLayout()

        confirm_button = QPushButton("Confirm")
        confirm_button.clicked.connect(self.withdraw_money)

        back_button = QPushButton("Back")
        back_button.setObjectName("secondary")
        back_button.clicked.connect(lambda: self.app.stack.setCurrentWidget(self.app.main_page))

        buttons.addWidget(confirm_button)
        buttons.addWidget(back_button)

        layout.addRow(buttons)

        center.addWidget(left_space, 1)
        center.addWidget(card, 0)
        center.addWidget(right_space, 1)

        outer.addLayout(center)
        self.setLayout(outer)

    def withdraw_money(self):
        self.app.withdraw_money(float(self.amount_input.value()))

    def update_display(self, account, minimum):
        self.balance_label.setText(f"₱{account['current_balance']:,.2f}")
        self.rule_label.setText(f"Minimum withdrawal: ₱{minimum:,.2f}")
        self.amount_input.setValue(0)
