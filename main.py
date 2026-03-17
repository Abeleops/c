import sys
from datetime import date, datetime

from PyQt5.QtWidgets import QApplication, QFrame, QInputDialog, QMainWindow, QMessageBox, QStackedWidget, QVBoxLayout, QLabel

from database import delete_account, generate_account_number, load_account, save_account
from login_page import LoginPage
from signup_page import SignupPage
from main_page import MainPage
from withdraw_page import WithdrawPage


class BankingApp(QMainWindow):
    BANK_NAME = "4ps Bank"
    GROUP_MEMBERS = "Created by 4ps "

    MIN_OPENING = {
        "Savings Account": 5000,
        "Current Account": 10000,
    }

    MIN_DEPOSIT = {
        "Savings Account": 300,
        "Current Account": 500,
    }

    MIN_WITHDRAW = {
        "Savings Account": 300,
        "Current Account": 500,
    }

    def __init__(self):
        super().__init__()
        self.current_account = None

        self.setWindowTitle(self.BANK_NAME)
        self.setMinimumSize(1000, 640)

        self.stack = QStackedWidget()
        self.setCentralWidget(self.stack)

        self.login_page = LoginPage(self)
        self.signup_page = SignupPage(self)
        self.main_page = MainPage(self)
        self.withdraw_page = WithdrawPage(self)

        self.stack.addWidget(self.login_page)
        self.stack.addWidget(self.signup_page)
        self.stack.addWidget(self.main_page)
        self.stack.addWidget(self.withdraw_page)

        self.setStyleSheet("""
            QWidget {
                background-color: #f4f7fb;
                color: #1f2937;
                font-family: Segoe UI;
                font-size: 13px;
            }
            QLabel#title {
                font-size: 28px;
                font-weight: bold;
                color: #163a5f;
            }
            QLabel#subtitle {
                color: #607086;
                font-size: 13px;
            }
            QFrame#card {
                background-color: white;
                border: 1px solid #d8e1ea;
                border-radius: 16px;
            }
            QLabel#cardTitle {
                font-size: 18px;
                font-weight: bold;
                color: #163a5f;
                background: transparent;
            }
            QLabel#bigBalance {
                font-size: 24px;
                font-weight: bold;
                color: #0f4c81;
                background: transparent;
            }
            QLabel#smallText {
                color: #6b7280;
                background: transparent;
            }
            QLineEdit, QComboBox, QDateEdit, QSpinBox, QTextEdit {
                background-color: #ffffff;
                border: 1px solid #cfd8e3;
                border-radius: 10px;
                padding: 8px;
            }
            QPushButton {
                background-color: #184e77;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 10px 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #23659a;
            }
            QPushButton#secondary {
                background-color: #e8f1fb;
                color: #184e77;
            }
            QPushButton#danger {
                background-color: #b91c1c;
                color: white;
            }
            QTextEdit {
                padding: 10px;
            }
        """)

    def make_page_header(self, title, subtitle):
        wrapper = QVBoxLayout()
        wrapper.setContentsMargins(28, 24, 28, 24)
        wrapper.setSpacing(14)

        title_label = QLabel(title)
        title_label.setObjectName("title")

        subtitle_label = QLabel(subtitle)
        subtitle_label.setObjectName("subtitle")

        wrapper.addWidget(title_label)
        wrapper.addWidget(subtitle_label)
        return wrapper

    def make_card(self):
        card = QFrame()
        card.setObjectName("card")
        return card

    def show_message(self, title, text, icon=QMessageBox.Information):
        box = QMessageBox(self)
        box.setWindowTitle(f"{self.BANK_NAME} - {title}")
        box.setText(text)
        box.setIcon(icon)
        box.exec_()

    def calculate_age(self, birthday):
        today = date.today()
        years = today.year - birthday.year
        if (today.month, today.day) < (birthday.month, birthday.day):
            years -= 1
        return years

    def create_account(self, name, birthday, contact, address, account_type, initial_deposit, pin, gender):
        if name == "" or contact == "" or address == "" or pin == "" or gender == "":
            self.show_message("Sign Up", "Please complete all fields.", QMessageBox.Warning)
            return

        if self.calculate_age(birthday) < 18:
            self.show_message("Sign Up", "Your age is not yet allowed to open an account.", QMessageBox.Warning)
            return

        if not pin.isdigit() or len(pin) != 6:
            self.show_message("Sign Up", "PIN must be a 6-digit number.", QMessageBox.Warning)
            return

        minimum = self.MIN_OPENING[account_type]
        if initial_deposit < minimum:
            self.show_message(
                "Sign Up",
                f"Initial deposit is not sufficient.\nMinimum for {account_type} is ₱{minimum:,.2f}.",
                QMessageBox.Warning,
            )
            return

        account_number = generate_account_number()

        account = {
            "account_number": account_number,
            "name": name,
            "birthday": birthday.isoformat(),
            "contact_number": contact,
            "address": address,
            "account_type": account_type,
            "initial_deposit": initial_deposit,
            "current_balance": initial_deposit,
            "pin": pin,
            "transactions": [
                f"{datetime.now():%Y-%m-%d %H:%M:%S} - Account opened with ₱{initial_deposit:,.2f}"
            ],
        }

        save_account(account)

        self.show_message("Sign Up", f"Account created successfully.\nYour account number is {account_number}")
        self.signup_page.clear_fields()
        self.stack.setCurrentWidget(self.login_page)

    def login_account(self, account_number, pin):
        account = load_account(account_number)

        if account is None:
            self.show_message(
                "Login",
                "There is no account yet. Please create a new one first.",
                QMessageBox.Warning,
            )
            return

        if account["pin"] != pin:
            self.show_message("Login", "Incorrect PIN.", QMessageBox.Warning)
            return

        self.current_account = account
        self.login_page.clear_fields()
        self.update_pages()
        self.stack.setCurrentWidget(self.main_page)

    def update_pages(self):
        if self.current_account is None:
            return

        self.main_page.update_display(self.current_account)
        minimum = self.MIN_WITHDRAW[self.current_account["account_type"]]
        self.withdraw_page.update_display(self.current_account, minimum)

    def require_login(self):
        if self.current_account is None:
            self.show_message(
                "Account",
                "There is no account yet. Please create a new one first.",
                QMessageBox.Warning,
            )
            self.stack.setCurrentWidget(self.login_page)
            return False
        return True

    def open_withdraw_page(self):
        if not self.require_login():
            return
        self.update_pages()
        self.stack.setCurrentWidget(self.withdraw_page)

    def deposit_money(self):
        if not self.require_login():
            return

        minimum = self.MIN_DEPOSIT[self.current_account["account_type"]]

        amount, ok = QInputDialog.getDouble(
            self,
            f"{self.BANK_NAME} - Deposit",
            f"Enter amount to deposit\nMinimum: ₱{minimum:,.2f}",
            0,
            0,
            10000000,
            2,
        )

        if not ok:
            return

        if amount < minimum:
            self.show_message("Deposit", "Entered amount is not valid.", QMessageBox.Warning)
            return

        confirm = QMessageBox.question(
            self,
            f"{self.BANK_NAME} - Confirm Deposit",
            f"Proceed with deposit of ₱{amount:,.2f}?",
            QMessageBox.Yes | QMessageBox.No,
        )

        if confirm != QMessageBox.Yes:
            return

        self.current_account["current_balance"] += amount
        self.current_account["transactions"].append(
            f"{datetime.now():%Y-%m-%d %H:%M:%S} - Deposit: ₱{amount:,.2f}"
        )

        save_account(self.current_account)
        self.update_pages()
        self.main_page.output_box.setPlainText(
            f"Deposit successful.\nNew balance: ₱{self.current_account['current_balance']:,.2f}"
        )
        self.show_message("Deposit", "Transaction successful.")

    def withdraw_money(self, amount):
        if not self.require_login():
            return

        minimum = self.MIN_WITHDRAW[self.current_account["account_type"]]
        balance = self.current_account["current_balance"]

        if amount < minimum or amount > balance:
            self.show_message("Withdraw", "Entered amount is not valid.", QMessageBox.Warning)
            return

        confirm = QMessageBox.question(
            self,
            f"{self.BANK_NAME} - Confirm Withdrawal",
            f"Proceed with withdrawal of ₱{amount:,.2f}?",
            QMessageBox.Yes | QMessageBox.No,
        )

        if confirm != QMessageBox.Yes:
            return

        self.current_account["current_balance"] -= amount
        self.current_account["transactions"].append(
            f"{datetime.now():%Y-%m-%d %H:%M:%S} - Withdrawal: ₱{amount:,.2f}"
        )

        save_account(self.current_account)
        self.update_pages()
        self.main_page.output_box.setPlainText(
            f"Withdrawal successful.\nNew balance: ₱{self.current_account['current_balance']:,.2f}"
        )
        self.show_message("Withdraw", "Transaction successful.")
        self.stack.setCurrentWidget(self.main_page)

    def view_account_info(self):
        if not self.require_login():
            return

        text = (
            f"Name: {self.current_account['name']}\n"
            f"Birthday: {self.current_account['birthday']}\n"
            f"Contact Number: {self.current_account['contact_number']}\n"
            f"Address: {self.current_account['address']}\n"
            f"Account Type: {self.current_account['account_type']}\n"
            f"Initial Deposit: ₱{self.current_account['initial_deposit']:,.2f}\n"
            f"Current Balance: ₱{self.current_account['current_balance']:,.2f}"
        )
        self.main_page.output_box.setPlainText(text)

    def view_transaction_history(self):
        if not self.require_login():
            return

        transactions = self.current_account["transactions"]

        if len(transactions) == 0:
            self.main_page.output_box.setPlainText("No transactions yet.")
        else:
            self.main_page.output_box.setPlainText("\n".join(transactions))

    def close_account(self):
        if not self.require_login():
            return

        balance = self.current_account["current_balance"]

        confirm = QMessageBox.question(
            self,
            f"{self.BANK_NAME} - Close Account",
            f"Close this account and release ₱{balance:,.2f} to the user?",
            QMessageBox.Yes | QMessageBox.No,
        )

        if confirm != QMessageBox.Yes:
            return

        account_number = self.current_account["account_number"]
        delete_account(account_number)

        self.current_account = None
        self.main_page.output_box.clear()

        self.show_message("Close Account", f"Account is closed.\nReleased amount: ₱{balance:,.2f}")
        self.stack.setCurrentWidget(self.login_page)

    def logout(self):
        if self.current_account is not None:
            save_account(self.current_account)

        self.current_account = None
        self.main_page.output_box.clear()
        self.stack.setCurrentWidget(self.login_page)

    def closeEvent(self, event):
        if self.current_account is not None:
            save_account(self.current_account)

        thanks = QMessageBox(self)
        thanks.setWindowTitle(f"{self.BANK_NAME} - Exit")
        thanks.setText(f"Thank you for using {self.BANK_NAME}.\n{self.GROUP_MEMBERS}")
        thanks.setIcon(QMessageBox.Information)
        thanks.exec_()
        event.accept()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = BankingApp()
    window.show()
    sys.exit(app.exec_())
