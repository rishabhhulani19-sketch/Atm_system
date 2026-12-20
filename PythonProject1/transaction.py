from datetime import datetime
from config import CURRENCY
from storage import append_transaction, save_receipt


def record_transaction(account_no: str, txn_type: str, amount: float, balance_after: float) -> str:
    """Log a transaction to transactions.txt and save a receipt to last_receipt.txt."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    log_entry = (
        f"{timestamp} | {txn_type:<8} | "
        f"{CURRENCY}{amount:>10,.2f} | Bal: {CURRENCY}{balance_after:,.2f}"
    )
    append_transaction(log_entry)

    receipt_text = (
        "=======================================\n"
        "          ATM TRANSACTION RECEIPT      \n"
        "=======================================\n"
        f"Date/Time   : {timestamp}\n"
        f"Account No  : {account_no}\n"
        f"Transaction : {txn_type}\n"
        f"Amount      : {CURRENCY}{amount:,.2f}\n"
        f"Balance     : {CURRENCY}{balance_after:,.2f}\n"
        "=======================================\n"
        "     Thank you for using our ATM!      \n"
    )
    save_receipt(receipt_text)
    return receipt_text