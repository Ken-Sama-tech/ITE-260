from typing import TypedDict, Literal


class Transaction(TypedDict):
    reference: int
    date: str
    type: Literal["withdraw", "deposit"]
    amount: int


class Account(TypedDict):
    name: str
    account_number: int
    email: str
    password: str
    balance: int | float
    transactions: list[Transaction] | None


account_field_filler: Account = {
    "account_number": 0,
    "name": "",
    "email": "",
    "password": "",
    "balance": 0,
    "transactions": []
}
