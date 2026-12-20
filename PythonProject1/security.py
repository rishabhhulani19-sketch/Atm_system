import hashlib
from config import MAX_LOGIN_ATTEMPTS


def is_valid_pin(pin: str) -> bool:
    """Return True if PIN is exactly 4 numeric digits."""
    return len(pin) == 4 and pin.isdigit()


def hash_pin(pin: str) -> str:
    """Return the SHA-256 hash of a PIN."""
    return hashlib.sha256(pin.encode("utf-8")).hexdigest()


def verify_pin(entered_pin: str, stored_pin: str) -> bool:
    """Verify entered PIN against either a hashed or plain-text stored PIN."""
    if len(stored_pin) == 64:  # SHA-256 hex digest length
        return hash_pin(entered_pin) == stored_pin
    return entered_pin == stored_pin


def authenticate(stored_pin: str) -> bool:
    """Prompt the user for a 4-digit PIN with limited attempts."""
    print("\n========== ATM LOGIN ==========")
    attempts = MAX_LOGIN_ATTEMPTS

    while attempts > 0:
        entered_pin = input("Enter 4-digit PIN: ").strip()
        if verify_pin(entered_pin, stored_pin):
            print("Login successful!\n")
            return True

        attempts -= 1
        print("Incorrect PIN.")
        if attempts > 0:
            print(f"Attempts remaining: {attempts}")
        else:
            print("Account locked due to too many failed attempts.")

    return False