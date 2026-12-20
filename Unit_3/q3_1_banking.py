# Name: <Your Name>
# Roll Number: <Your Roll No>
# Unit: 3
# Question: 3.1

class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, account_no, holder, balance=0.0):
        if not self.validate_account_number(account_no):
            raise ValueError("Account number must be exactly 6 digits.")
        if balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self._account_no = account_no
        self.holder = holder
        self.__balance = balance
        self.history = [f"Opened with {balance:.2f}"]
        BankAccount.total_accounts += 1

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive.")
        self.__balance += amount
        self.history.append(f"Deposit +{amount:.2f}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive.")
        if amount > self.__balance:
            raise ValueError("Insufficient funds (overdraft not allowed).")
        self.__balance -= amount
        self.history.append(f"Withdraw -{amount:.2f}")

    def transfer(self, other, amount):
        if other is self:
            raise ValueError("Cannot transfer to the same account.")
        self.withdraw(amount)
        other.deposit(amount)
        self.history.append(f"Transferred {amount:.2f} to {other._account_no}")

    @classmethod
    def set_interest_rate(cls, rate):
        if rate < 0:
            raise ValueError("Rate cannot be negative.")
        cls.interest_rate = rate

    @staticmethod
    def validate_account_number(number):
        return number.isdigit() and len(number) == 6


accounts = {}


def find(prompt="Account number: "):
    number = input(prompt).strip()
    if number not in accounts:
        raise ValueError("Account not found.")
    return accounts[number]


while True:
    print("\n1.Open 2.Deposit 3.Withdraw 4.Transfer 5.Details 6.Set rate 7.Exit")
    choice = input("Choice: ").strip()
    try:
        if choice == "1":
            number = input("New 6-digit account number: ").strip()
            if number in accounts:
                raise ValueError("Account already exists.")
            holder = input("Holder name: ").strip()
            accounts[number] = BankAccount(number, holder, float(input("Opening balance: ")))
            print("Account created. Total accounts:", BankAccount.total_accounts)
        elif choice == "2":
            account = find()
            account.deposit(float(input("Amount: ")))
            print("Balance:", account.balance)
        elif choice == "3":
            account = find()
            account.withdraw(float(input("Amount: ")))
            print("Balance:", account.balance)
        elif choice == "4":
            source = find("From account: ")
            target = find("To account: ")
            source.transfer(target, float(input("Amount: ")))
            print("Transfer complete.")
        elif choice == "5":
            account = find()
            print(f"Holder: {account.holder}\nBalance: {account.balance:.2f}")
            print(f"Yearly interest at {BankAccount.interest_rate}%: "
                  f"{account.balance * BankAccount.interest_rate / 100:.2f}")
            print("History:", *account.history, sep="\n  ")
        elif choice == "6":
            BankAccount.set_interest_rate(float(input("New rate %: ")))
            print("Rate updated.")
        elif choice == "7":
            break
        else:
            print("Invalid choice.")
    except ValueError as error:
        print("Error:", error)
