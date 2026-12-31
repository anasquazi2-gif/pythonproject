import sys

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except OSError:
        pass

CURRENCY = "Rs."


def check_balance(balance: float) -> None:
    print(f"\nCurrent Account Balance: {CURRENCY} {balance:,.2f}")


def deposit(balance: float, history: list[str], amount: float) -> float:
    if amount <= 0:
        print("Invalid amount: Deposit amount must be greater than 0.")
        return balance

    balance += amount
    history.append(f"DEPOSIT    | +{CURRENCY} {amount:,.2f} | Balance: {CURRENCY} {balance:,.2f}")
    print(f"Success: {CURRENCY} {amount:,.2f} deposited.")
    return balance


def withdraw(balance: float, history: list[str], amount: float) -> float:
    if amount <= 0:
        print("Invalid amount: Withdrawal amount must be greater than 0.")
        return balance

    if amount > balance:
        print(f"Transaction declined: Insufficient balance (Available: {CURRENCY} {balance:,.2f}).")
        return balance

    balance -= amount
    history.append(f"WITHDRAWAL | -{CURRENCY} {amount:,.2f} | Balance: {CURRENCY} {balance:,.2f}")
    print(f"Success: {CURRENCY} {amount:,.2f} withdrawn.")
    return balance


def show_history(history: list[str]) -> None:
    print("\n--- Transaction History ---")
    if not history:
        print("No transactions yet.")
    else:
        for entry in history:
            print(entry)


def read_amount(prompt: str) -> float | None:
    raw = input(prompt).strip()
    try:
        return float(raw)
    except ValueError:
        print("Invalid input: Please enter a numeric amount.")
        return None


def run_simulator(initial_balance: float = 5000.0) -> None:
    balance = initial_balance
    history: list[str] = []

    print("=" * 48)
    print("       BANKING TRANSACTION SIMULATOR")
    print("=" * 48)
    check_balance(balance)

    while True:
        print("\nChoose an option:")
        print("1. Deposit Money")
        print("2. Withdraw Money")
        print("3. Check Balance")
        print("4. View Transaction History")
        print("5. Exit")

        choice = input("Enter choice (1-5): ").strip()

        if choice == "1":
            amount = read_amount(f"Enter deposit amount ({CURRENCY}): ")
            if amount is not None:
                balance = deposit(balance, history, amount)
        elif choice == "2":
            amount = read_amount(f"Enter withdrawal amount ({CURRENCY}): ")
            if amount is not None:
                balance = withdraw(balance, history, amount)
        elif choice == "3":
            check_balance(balance)
        elif choice == "4":
            show_history(history)
        elif choice == "5":
            print("\nThank you for banking with us. Final summary:")
            check_balance(balance)
            show_history(history)
            break
        else:
            print("Invalid choice: Please select a number from 1 to 5.")


if __name__ == "__main__":
    run_simulator(initial_balance=5000.0)