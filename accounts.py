from models import Account, Transaction
import json
import random
from datetime import datetime
from rich.console import Console

console = Console()


def generate_uniq_id() -> int:
    res = random.sample(range(10000, 99999), 5)
    return res[0]


class Accounts():
    def __init__(self) -> None:
        self.accounts_file_path = "accounts.json"
        self.accounts: list[Account] = []

        with open(self.accounts_file_path, "r") as f:
            contents = f.read()
            data: list[Account] = json.loads(contents)
            for i in data:
                self.accounts.append(i)

    def get_by_email(self, email: str) -> Account | None:
        for account in self.accounts:
            if account.get("email") == email:
                return account
        else:
            return None

    def update_balance(self, account_number: int, amount: int) -> None:
        for account in self.accounts:
            if account.get("account_number") == account_number:
                current_balance = account.get("balance")
                new_amount = current_balance + amount

                if new_amount < 0:
                    console.print(
                        "Invalid withdrawal amount",
                        style="red bold")
                    return

                new_transaction: Transaction = {
                    "amount": amount,
                    "type": "deposit" if new_amount > current_balance else "withdraw",
                    "reference": generate_uniq_id(),
                    "date": str(datetime.now())
                }
                account["balance"] = new_amount

                if not account["transactions"]:
                    account["transactions"] = [
                        new_transaction
                    ]
                else:
                    account["transactions"].append(new_transaction)

                with open(self.accounts_file_path, "w") as f:
                    f.write(json.dumps(self.accounts))
                console.print("Transaction complete", style="green bold")

    def add_new_account(self, credentials: Account) -> None:
        new_account: Account = credentials

        self.accounts.append(new_account)

        with open(self.accounts_file_path, "w") as f:
            f.write(json.dumps(self.accounts))


accounts = Accounts()
