from accounts import Account, Accounts, generate_uniq_id
from rich.console import Console

console = Console()


class Authentication():
    accounts = Accounts()

    @classmethod
    def login(cls, email: str, password: str) -> Account | None:
        account = cls.accounts.get_by_email(email)

        if not account:
            print("No such account")
            return

        if password == account.get("password"):
            console.print("Logged in", style="green bold")
            return account
        else:
            console.print("Incorrect password", style="red bold")
            return

    @classmethod
    def sign_up(cls, name: str, email: str, password: str) -> None:

        account_exist = False if not cls.accounts.get_by_email(email) else True

        if account_exist:
            console.print(
                f"Account with email '{email}' already exist", style="yellow bold")
            return

        cls.accounts.add_new_account({
            "name": name,
            "account_number": generate_uniq_id(),
            "balance": 0,
            "email": email,
            "password": password,
            "transactions": []
        })

        account = cls.accounts.get_by_email(email)

        if not account:
            console.print(
                "Some error occured while creating your account. Please try again later", style="red bold")
            return
        console.print("Your account have been created!", style="green bold")
        print("Name:", account["name"].capitalize())
        print("Email:", account["email"])
        print("Account_number:",  account["account_number"])
        print("Balance:", account["balance"])
        console.print(
            "You can now log in with your new account!",
            style="green bold"
        )


auth = Authentication()
