from account import Account
from config import CURRENCY
from security import authenticate, is_valid_pin, verify_pin
from storage import (
    load_account_data,
    read_last_receipt,
    read_transactions,
    save_account_data,
)
from transaction import record_transaction


class ATM:
    def __init__(self):
        data = load_account_data()
        self.account = Account.from_dict(data)

    def _save(self) -> None:
        save_account_data(self.account.to_dict())

    def _get_amount_input(self, prompt: str) -> float | None:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            return None

    def check_balance(self) -> None:
        print(f"\nCurrent Balance: {CURRENCY}{self.account.balance:,.2f}")

    def deposit(self) -> None:
        amount = self._get_amount_input(f"\nEnter amount to deposit ({CURRENCY}): ")
        if amount is None:
            return

        success, message = self.account.deposit(amount)
        print(message)
        if success:
            self._save()
            record_transaction(self.account.account_no, "DEPOSIT", amount, self.account.balance)
            print(f"Updated Balance: {CURRENCY}{self.account.balance:,.2f}")

    def withdraw(self) -> None:
        amount = self._get_amount_input(f"\nEnter amount to withdraw ({CURRENCY}): ")
        if amount is None:
            return

        success, message = self.account.withdraw(amount)
        print(message)
        if success:
            self._save()
            record_transaction(self.account.account_no, "WITHDRAW", amount, self.account.balance)
            print(f"Remaining Balance: {CURRENCY}{self.account.balance:,.2f}")

    def mini_statement(self) -> None:
        print("\n========== MINI STATEMENT ==========")
        txns = read_transactions(limit=10)
        if not txns:
            print("No transactions found.")
            return
        for line in txns:
            print(line)

    def view_last_receipt(self) -> None:
        print("\n" + read_last_receipt())

    def change_pin(self) -> None:
        print("\n========== CHANGE PIN ==========")
        current_pin = input("Enter current 4-digit PIN: ").strip()
        if not verify_pin(current_pin, self.account.pin):
            print("Incorrect current PIN.")
            return

        new_pin = input("Enter new 4-digit PIN: ").strip()
        if not is_valid_pin(new_pin):
            print("Invalid PIN. PIN must be exactly 4 digits.")
            return

        if new_pin == current_pin:
            print("New PIN cannot be the same as the current PIN.")
            return

        confirm_pin = input("Confirm new 4-digit PIN: ").strip()
        if new_pin != confirm_pin:
            print("PINs do not match. PIN was not changed.")
            return

        success, message = self.account.change_pin(new_pin)
        print(message)
        if success:
            self._save()

    def run(self) -> None:
        print("=======================================")
        print("     ATM MACHINE MANAGEMENT SYSTEM     ")
        print("=======================================")

        if not authenticate(self.account.pin):
            return

        while True:
            print("\n========== MAIN MENU ==========")
            print("1. Check Balance")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Mini Statement")
            print("5. View Last Receipt")
            print("6. Change PIN")
            print("7. Exit")

            choice = input("Select an option (1-7): ").strip()

            if choice == "1":
                self.check_balance()
            elif choice == "2":
                self.deposit()
            elif choice == "3":
                self.withdraw()
            elif choice == "4":
                self.mini_statement()
            elif choice == "5":
                self.view_last_receipt()
            elif choice == "6":
                self.change_pin()
            elif choice == "7":
                print("\nThank you for using the ATM. Goodbye!")
                break
            else:
                print("Invalid choice. Please select a number between 1 and 7.")