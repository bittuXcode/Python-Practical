# Name: Bittu Kumar
# Roll Number: RU-25-10412
# Unit: Unit 3 - Object-Oriented Programming in Python
# Question Number: 3.1 - Multi-Account Banking Application

from datetime import datetime


class BankAccount:
    """Represents a bank account demonstrating encapsulation, class/static methods, and overdraft guard."""

    total_accounts: int = 0
    bank_interest_rate: float = 4.5  # annual percentage

    def __init__(self, account_number: str, holder_name: str, initial_balance: float = 0.0) -> None:
        if not BankAccount.validate_account_number(account_number):
            raise ValueError("Invalid account number. Use 6-12 alphanumeric characters (e.g., ACC1001).")
        if not holder_name.strip():
            raise ValueError("Account holder name cannot be empty.")
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative.")

        self._account_number: str = account_number.strip().upper()
        self.holder_name: str = holder_name.strip()
        self.__balance: float = float(initial_balance)
        self.transactions: list[str] = []

        BankAccount.total_accounts += 1
        self._log_transaction(f"Account opened with balance Rs. {self.__balance:.2f}")

    def _log_transaction(self, description: str) -> None:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.transactions.append(f"[{timestamp}] {description} | Bal: Rs. {self.__balance:.2f}")

    def get_balance(self) -> float:
        return self.__balance

    def get_account_number(self) -> str:
        return self._account_number

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero.")
        self.__balance += amount
        self._log_transaction(f"Deposited Rs. {amount:.2f}")

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")
        if amount > self.__balance:
            raise ValueError(
                f"Overdraft blocked: requested Rs. {amount:.2f}, available Rs. {self.__balance:.2f}."
            )
        self.__balance -= amount
        self._log_transaction(f"Withdrew Rs. {amount:.2f}")

    def transfer(self, target_account: "BankAccount", amount: float) -> None:
        if target_account is self:
            raise ValueError("Cannot transfer to the same account.")
        self.withdraw(amount)
        target_account.deposit(amount)
        self._log_transaction(f"Transferred Rs. {amount:.2f} -> {target_account.get_account_number()}")
        target_account._log_transaction(f"Received Rs. {amount:.2f} <- {self.get_account_number()}")

    def apply_annual_interest(self) -> float:
        interest = round(self.__balance * (BankAccount.bank_interest_rate / 100.0), 2)
        self.__balance += interest
        self._log_transaction(f"Interest credited @ {BankAccount.bank_interest_rate:.2f}%: Rs. {interest:.2f}")
        return interest

    def print_statement(self) -> None:
        print(f"\n--- Statement: {self._account_number} ({self.holder_name}) ---")
        print(f"Current Balance: Rs. {self.__balance:.2f} | Bank Rate: {BankAccount.bank_interest_rate:.2f}%")
        for entry in self.transactions:
            print(" ", entry)

    @classmethod
    def update_interest_rate(cls, new_rate: float) -> None:
        if new_rate <= 0 or new_rate > 25:
            raise ValueError("Interest rate must be between 0 and 25%.")
        cls.bank_interest_rate = float(new_rate)

    @staticmethod
    def validate_account_number(account_number: str) -> bool:
        cleaned = account_number.strip()
        return 6 <= len(cleaned) <= 12 and cleaned.isalnum()


def main() -> None:
    print("==================================================")
    print("   UNIT 3.1: MULTI-ACCOUNT BANKING APPLICATION")
    print("==================================================")

    accounts: dict[str, BankAccount] = {
        "ACC1001": BankAccount("ACC1001", "Bittu Kumar", 15000.0),
        "ACC1002": BankAccount("ACC1002", "Aarav Sharma", 8000.0),
    }

    while True:
        print(f"\n[Total Accounts: {BankAccount.total_accounts} | Interest Rate: {BankAccount.bank_interest_rate:.2f}%]")
        print("1. Open New Account")
        print("2. Deposit Money")
        print("3. Withdraw Money (Overdraft Guard)")
        print("4. Transfer Between Accounts")
        print("5. Update Bank Interest Rate (@classmethod)")
        print("6. Apply Annual Interest & View Account Statement")
        print("7. List All Accounts")
        print("8. Exit")

        choice = input("Enter choice (1-8): ").strip()

        try:
            if choice == "1":
                acc_no = input("Enter new Account No (6-12 alphanumeric, e.g., ACC1003): ").strip().upper()
                if acc_no in accounts:
                    print("Error: Account number already exists.")
                    continue
                name = input("Enter holder name: ").strip()
                bal = float(input("Enter opening balance (Rs.): ").strip())
                accounts[acc_no] = BankAccount(acc_no, name, bal)
                print(f"Account {acc_no} opened successfully!")

            elif choice == "2":
                acc_no = input("Enter Account No: ").strip().upper()
                if acc_no not in accounts:
                    print("Error: Account not found.")
                    continue
                amt = float(input("Enter deposit amount (Rs.): ").strip())
                accounts[acc_no].deposit(amt)
                print(f"Deposited! New Balance: Rs. {accounts[acc_no].get_balance():.2f}")

            elif choice == "3":
                acc_no = input("Enter Account No: ").strip().upper()
                if acc_no not in accounts:
                    print("Error: Account not found.")
                    continue
                amt = float(input("Enter withdrawal amount (Rs.): ").strip())
                accounts[acc_no].withdraw(amt)
                print(f"Withdrawn! New Balance: Rs. {accounts[acc_no].get_balance():.2f}")

            elif choice == "4":
                src = input("From Account No: ").strip().upper()
                dst = input("To Account No  : ").strip().upper()
                if src not in accounts or dst not in accounts:
                    print("Error: One or both accounts not found.")
                    continue
                amt = float(input("Transfer amount (Rs.): ").strip())
                accounts[src].transfer(accounts[dst], amt)
                print("Transfer completed successfully!")

            elif choice == "5":
                rate = float(input("Enter new bank interest rate (%): ").strip())
                BankAccount.update_interest_rate(rate)
                print(f"Bank interest rate updated to {BankAccount.bank_interest_rate:.2f}%.")

            elif choice == "6":
                acc_no = input("Enter Account No: ").strip().upper()
                if acc_no not in accounts:
                    print("Error: Account not found.")
                    continue
                earned = accounts[acc_no].apply_annual_interest()
                print(f"Credited interest: Rs. {earned:.2f}")
                accounts[acc_no].print_statement()

            elif choice == "7":
                print("\n--- Registered Accounts ---")
                for acc in accounts.values():
                    print(f"{acc.get_account_number():<10} | {acc.holder_name:<18} | Rs. {acc.get_balance():>10.2f}")

            elif choice == "8":
                print("Exiting Banking Application. Goodbye!")
                break

            else:
                print("Invalid choice! Select 1-8.")

        except ValueError as ex:
            print(f"Error: {ex}")


if __name__ == "__main__":
    main()
