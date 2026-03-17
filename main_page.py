from PyQt5.QtWidgets import QHBoxLayout, QLabel, QPushButton, QTextEdit, QVBoxLayout, QWidget


class MainPage(QWidget):
    def __init__(self, app):
        super().__init__()
        self.app = app

        outer = self.app.make_page_header(self.app.BANK_NAME, "Main page")

        content = QVBoxLayout()
        content.setSpacing(16)

        top_row = QHBoxLayout()
        top_row.setSpacing(16)

        summary_card = self.app.make_card()
        summary_layout = QVBoxLayout(summary_card)
        summary_layout.setContentsMargins(22, 22, 22, 22)
        summary_layout.setSpacing(8)

        summary_title = QLabel("Account Overview")
        summary_title.setObjectName("cardTitle")

        self.name_label = QLabel("Name: -")
        self.number_label = QLabel("Account Number: -")
        self.type_label = QLabel("Account Type: -")

        balance_text = QLabel("Available Balance")
        balance_text.setObjectName("smallText")

        self.balance_label = QLabel("₱0.00")
        self.balance_label.setObjectName("bigBalance")

        summary_layout.addWidget(summary_title)
        summary_layout.addWidget(self.name_label)
        summary_layout.addWidget(self.number_label)
        summary_layout.addWidget(self.type_label)
        summary_layout.addSpacing(8)
        summary_layout.addWidget(balance_text)
        summary_layout.addWidget(self.balance_label)
        summary_layout.addStretch()

        action_card = self.app.make_card()
        action_layout = QVBoxLayout(action_card)
        action_layout.setContentsMargins(22, 22, 22, 22)
        action_layout.setSpacing(10)

        action_title = QLabel("Actions")
        action_title.setObjectName("cardTitle")

        deposit_button = QPushButton("Deposit")
        deposit_button.clicked.connect(self.app.deposit_money)

        withdraw_button = QPushButton("Withdraw")
        withdraw_button.clicked.connect(self.app.open_withdraw_page)

        info_button = QPushButton("View Account Information")
        info_button.clicked.connect(self.app.view_account_info)

        history_button = QPushButton("View Transactions")
        history_button.clicked.connect(self.app.view_transaction_history)

        close_button = QPushButton("Close Account")
        close_button.setObjectName("danger")
        close_button.clicked.connect(self.app.close_account)

        logout_button = QPushButton("Logout")
        logout_button.setObjectName("secondary")
        logout_button.clicked.connect(self.app.logout)

        action_layout.addWidget(action_title)
        action_layout.addWidget(deposit_button)
        action_layout.addWidget(withdraw_button)
        action_layout.addWidget(info_button)
        action_layout.addWidget(history_button)
        action_layout.addWidget(close_button)
        action_layout.addWidget(logout_button)
        action_layout.addStretch()

        top_row.addWidget(summary_card, 2)
        top_row.addWidget(action_card, 1)

        output_card = self.app.make_card()
        output_layout = QVBoxLayout(output_card)
        output_layout.setContentsMargins(18, 18, 18, 18)
        output_layout.setSpacing(10)

        output_title = QLabel("Details")
        output_title.setObjectName("cardTitle")

        self.output_box = QTextEdit()
        self.output_box.setReadOnly(True)

        output_layout.addWidget(output_title)
        output_layout.addWidget(self.output_box)

        content.addLayout(top_row)
        content.addWidget(output_card, 1)

        outer.addLayout(content)
        self.setLayout(outer)

    def update_display(self, account):
        self.name_label.setText(f"Name: {account['name']}")
        self.number_label.setText(f"Account Number: {account['account_number']}")
        self.type_label.setText(f"Account Type: {account['account_type']}")
        self.balance_label.setText(f"₱{account['current_balance']:,.2f}")
        self.output_box.setPlainText("Welcome.\n\nChoose an action on the right to manage this account.")
