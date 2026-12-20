from config import MAX_WITHDRAWAL_LIMIT
from security import hash_pin, is_valid_pin


class Account:
    def __init__(self, account_no: str, holder_name: str, pin: str, balance: float):
        self.account_no = account_no
        self.holder_name = holder_name
        self.pin = pin
        self.balance = float(balance)

    def deposit(self, amount: float) -> tuple[bool, str]:
        if amount <= 0:
            return False, "Deposit amount must be greater than zero."
        self.balance += amount
        return True, "Deposit successful."

    def withdraw(self, amount: float) -> tuple[bool, str]:
        if amount <= 0:
            return False, "Withdrawal amount must be greater than zero."
        if amount > MAX_WITHDRAWAL_LIMIT:
            return False, f"Amount exceeds single withdrawal limit ({MAX_WITHDRAWAL_LIMIT:,.2f})."
        if amount > self.balance:
            return False, "Insufficient balance."
        self.balance -= amount
        return True, "Withdrawal successful."

    def change_pin(self, new_pin: str) -> tuple[bool, str]:
        if not is_valid_pin(new_pin):
            return False, "Invalid PIN. PIN must be exactly 4 digits."
        self.pin = hash_pin(new_pin)
        return True, "PIN changed successfully!"

    def to_dict(self) -> dict:
        return {
            "account_no": self.account_no,
            "holder_name": self.holder_name,
            "pin": self.pin,
            "balance": self.balance,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Account":
        return cls(
            account_no=data["account_no"],
            holder_name=data["holder_name"],
            pin=data["pin"],
            balance=data["balance"],
        )