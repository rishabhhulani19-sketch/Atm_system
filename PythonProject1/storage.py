import json
import os
from config import (
    DATA_FILE,
    DEFAULT_ACCOUNT_NO,
    DEFAULT_BALANCE,
    DEFAULT_HOLDER_NAME,
    DEFAULT_PIN,
    RECEIPT_FILE,
    TRANSACTIONS_FILE,
)
from security import hash_pin


def get_default_data() -> dict:
    return {
        "account_no": DEFAULT_ACCOUNT_NO,
        "holder_name": DEFAULT_HOLDER_NAME,
        "pin": hash_pin(DEFAULT_PIN),
        "balance": DEFAULT_BALANCE,
    }


def load_account_data() -> dict:
    """Load account data from atm_data.json, or create defaults if missing/corrupt."""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, dict) and "pin" in data and "balance" in data:
                data.setdefault("account_no", DEFAULT_ACCOUNT_NO)
                data.setdefault("holder_name", DEFAULT_HOLDER_NAME)
                return data
        except (json.JSONDecodeError, OSError):
            print("Warning: atm_data.json was corrupted. Resetting to default account.")

    default_data = get_default_data()
    save_account_data(default_data)
    return default_data


def save_account_data(data: dict) -> None:
    """Save account data to atm_data.json."""
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
    except OSError as e:
        print(f"Error saving account data: {e}")


def append_transaction(entry: str) -> None:
    """Append a single transaction line to transactions.txt."""
    try:
        with open(TRANSACTIONS_FILE, "a", encoding="utf-8") as f:
            f.write(entry + "\n")
    except OSError as e:
        print(f"Error logging transaction: {e}")


def read_transactions(limit: int = 10) -> list[str]:
    """Return the most recent transactions from transactions.txt."""
    if not os.path.exists(TRANSACTIONS_FILE):
        return []
    try:
        with open(TRANSACTIONS_FILE, "r", encoding="utf-8") as f:
            lines = [line.strip() for line in f if line.strip()]
        return lines[-limit:]
    except OSError:
        return []


def save_receipt(content: str) -> None:
    """Write the latest receipt to last_receipt.txt."""
    try:
        with open(RECEIPT_FILE, "w", encoding="utf-8") as f:
            f.write(content)
    except OSError as e:
        print(f"Error saving receipt: {e}")


def read_last_receipt() -> str:
    """Read and return the contents of last_receipt.txt."""
    if not os.path.exists(RECEIPT_FILE):
        return "No receipt available yet."
    try:
        with open(RECEIPT_FILE, "r", encoding="utf-8") as f:
            return f.read()
    except OSError:
        return "Unable to read last receipt."