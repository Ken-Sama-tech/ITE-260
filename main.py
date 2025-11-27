from authentication import Authentication
from accounts import Accounts
from rich.console import Console

auth = Authentication()
accounts = Accounts()
console = Console()


def start():

    console.print("Welcome client!", style="yellow bold")
    print("1: Log in")
    print("2. Sign up")
    print("3. Exit")

    login_or_signup: int = int(input("Enter the number of your choice: "))

    try:
        match login_or_signup:
            case 1:
                email = input("Enter your email: ").lower()
                password = input("Enter your password: ")
                account = auth.login(email, password)

                while account:
                    account = accounts.get_by_email(email)

                    if not account:
                        break

                    console.print("=======================", style="blue bold")
                    console.print(
                        "Balance:", account["balance"],
                        style="green bold"
                    )
                    print("1. Show Balance")
                    print("2. Deposit")
                    print("3. Withdraw")
                    print("4. Show Transactions")
                    print("5. exit")

                    action: int = int(input("Action: "))

                    match action:
                        case 1:
                            console.print(
                                "Balance:", account["balance"],
                                style="green bold"
                            )
                            continue
                        case 2:
                            amount = int(
                                input("Enter the amount to deposit: "))
                            accounts.update_balance(
                                account["account_number"], amount)
                            console.print(
                                "Balance:", account["balance"],
                                style="green bold"
                            )
                        case 3:
                            amount = int(
                                input("Enter the amount to withdraw: "))
                            accounts.update_balance(
                                account["account_number"], -amount)
                            console.print(
                                "Balance:", account["balance"],
                                style="green bold"
                            )
                        case 4:
                            transactions = account["transactions"]

                            if not transactions:
                                print("No transactions yet!")
                                continue
                            for transaction in transactions:
                                print(transaction)
                        case 5:
                            console.print("Exited", style="blue bold")
                            break
                        case _:
                            continue
            case 2:
                print("Provide the neccessary information to open new account".upper())
                name = input("Name: ")
                email = input("Email: ")
                password = input("Create password: ")
                auth.sign_up(
                    name=name,
                    email=email,
                    password=password
                )

            case 3:
                return

            case _:
                raise Exception("Invalid option")
    except Exception as e:
        console.print(f"Error: {e}", style="red bold")


if __name__ == "__main__":
    start()
