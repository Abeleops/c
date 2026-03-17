import json
import random
from pathlib import Path

DATA_FOLDER = Path("accounts_json")
DATA_FOLDER.mkdir(exist_ok=True)


def get_file_path(account_number):
    return DATA_FOLDER / f"{account_number}.json"


def generate_account_number():
    while True:
        account_number = str(random.randint(1000000000, 9999999999))
        if not get_file_path(account_number).exists():
            return account_number


def save_account(account):
    path = get_file_path(account["account_number"])
    with open(path, "w", encoding="utf-8") as file:
        json.dump(account, file, indent=4)


def load_account(account_number):
    path = get_file_path(account_number)
    if not path.exists():
        return None

    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def delete_account(account_number):
    path = get_file_path(account_number)
    if path.exists():
        path.unlink()
