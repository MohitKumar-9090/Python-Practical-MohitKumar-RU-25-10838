# Name: Mohit Kumar | Roll Number: RU-25-10838 | Unit: 3 | Question Number: 3.1
"""Interactive multi-account banking application demonstrating encapsulation."""

from datetime import datetime


class BankAccount:
    """A bank account with a protected number and private balance."""

    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_number: str, holder_name: str, opening_balance: float = 0.0):
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must be AC followed by six digits.")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self._account_number = account_number.upper()
        self.holder_name = holder_name.strip().title()
        self.__balance = float(opening_balance)
        self.transaction_history: list[dict[str, str | float]] = []
        BankAccount.total_accounts += 1
        self._record("Account opened", opening_balance)

    @staticmethod
    def validate_account_number(account_number: str) -> bool:
        """Validate the required AC123456 account-number format."""
        value = account_number.strip().upper()
        return len(value) == 8 and value.startswith("AC") and value[2:].isdigit()

    @classmethod
    def update_interest_rate(cls, new_rate_percent: float) -> None:
        """Update the shared annual interest rate from a percentage value."""
        if new_rate_percent < 0:
            raise ValueError("Interest rate cannot be negative.")
        cls.interest_rate = new_rate_percent / 100

    @property
    def balance(self) -> float:
        """Provide read-only access to the private balance."""
        return self.__balance

    def _record(self, description: str, amount: float) -> None:
        self.transaction_history.append(
            {
                "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "description": description,
                "amount": round(float(amount), 2),
                "balance": round(self.__balance, 2),
            }
        )

    def deposit(self, amount: float) -> None:
        """Deposit a positive amount."""
        if amount <= 0:
            raise ValueError("Deposit must be greater than zero.")
        self.__balance += amount
        self._record("Deposit", amount)

    def withdraw(self, amount: float) -> None:
        """Withdraw a positive amount while preventing overdrafts."""
        if amount <= 0:
            raise ValueError("Withdrawal must be greater than zero.")
        if amount > self.__balance:
            raise ValueError("Insufficient balance; overdrafts are not allowed.")
        self.__balance -= amount
        self._record("Withdrawal", -amount)

    def transfer(self, target: "BankAccount", amount: float) -> None:
        """Transfer funds between accounts after overdraft validation."""
        if target is self:
            raise ValueError("Source and target account must be different.")
        self.withdraw(amount)
        target.deposit(amount)
        self._record(f"Transfer to {target._account_number}", -amount)
        target._record(f"Transfer from {self._account_number}", amount)

    def summary(self) -> str:
        """Return a concise account statement."""
        return (
            f"{self._account_number} | {self.holder_name} | "
            f"Balance: Rs. {self.__balance:,.2f} | "
            f"Transactions: {len(self.transaction_history)}"
        )


def find_account(accounts: dict[str, BankAccount], prompt: str) -> BankAccount:
    """Look up a requested account or raise a clear ValueError."""
    account_number = input(prompt).strip().upper()
    if account_number not in accounts:
        raise ValueError("Account not found.")
    return accounts[account_number]


def print_menu() -> None:
    """Display banking actions."""
    print("\n=== Multi-Account Banking ===")
    print("1.Create  2.Deposit  3.Withdraw  4.Transfer")
    print("5.Account statement  6.List accounts  7.Update interest rate  0.Exit")


def main() -> None:
    """Run the banking command-line interface."""
    accounts: dict[str, BankAccount] = {}
    while True:
        print_menu()
        choice = input("Choose an action: ").strip()
        try:
            if choice == "1":
                account_number = input("Account number (AC123456): ").strip().upper()
                if account_number in accounts:
                    raise ValueError("That account number already exists.")
                holder_name = input("Account holder name: ").strip()
                opening_balance = float(input("Opening balance: ").strip())
                account = BankAccount(account_number, holder_name, opening_balance)
                accounts[account_number] = account
                print("Account created successfully.")
            elif choice == "2":
                account = find_account(accounts, "Account number: ")
                account.deposit(float(input("Deposit amount: ").strip()))
                print(f"New balance: Rs. {account.balance:,.2f}")
            elif choice == "3":
                account = find_account(accounts, "Account number: ")
                account.withdraw(float(input("Withdrawal amount: ").strip()))
                print(f"New balance: Rs. {account.balance:,.2f}")
            elif choice == "4":
                source = find_account(accounts, "Source account number: ")
                target = find_account(accounts, "Target account number: ")
                source.transfer(target, float(input("Transfer amount: ").strip()))
                print("Transfer completed.")
            elif choice == "5":
                account = find_account(accounts, "Account number: ")
                print(account.summary())
                for transaction in account.transaction_history:
                    print(
                        f"  {transaction['time']} | {transaction['description']}: "
                        f"Rs. {float(transaction['amount']):,.2f} "
                        f"(balance Rs. {float(transaction['balance']):,.2f})"
                    )
            elif choice == "6":
                print(f"Accounts: {BankAccount.total_accounts}; annual rate: {BankAccount.interest_rate:.2%}")
                for account in accounts.values():
                    print(account.summary())
            elif choice == "7":
                new_rate = float(input("New annual interest rate (%): ").strip())
                BankAccount.update_interest_rate(new_rate)
                print(f"Interest rate updated to {BankAccount.interest_rate:.2%}.")
            elif choice == "0":
                print("Banking session closed.")
                break
            else:
                print("Invalid menu choice.")
        except ValueError as error:
            print(f"Transaction failed: {error}")


if __name__ == "__main__":
    main()
