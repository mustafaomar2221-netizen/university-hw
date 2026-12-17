from abc import ABC, abstractmethod
from decimal import Decimal


class Account(ABC):
    def __init__(self, owner, opening_balance="0"):
        self.owner = owner
        self.__balance = Decimal("0")

        amount = Decimal(opening_balance)
        if not amount.is_finite() or amount < 0:
            raise ValueError("Opening balance must be zero or positive.")

        if amount > 0:
            self.deposit(amount)

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        amount = Decimal(str(amount))
        if not amount.is_finite() or amount <= 0:
            raise ValueError("Deposit amount must be positive.")

        self.__balance += amount

    def withdraw(self, amount):
        amount = Decimal(str(amount))
        if not amount.is_finite() or amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")

        if amount > self.__balance:
            raise ValueError("Insufficient balance.")

        self.__balance -= amount

    @abstractmethod
    def calculate_adjustment(self):
        """Return a positive benefit or a negative fee."""

    def __str__(self):
        return f"{self.owner} | Balance: {self.balance:.2f} AFN"


class SavingsAccount(Account):
    def calculate_adjustment(self):
        interest = self.balance * Decimal("0.03")
        return interest.quantize(Decimal("0.01"))


class CurrentAccount(Account):
    def calculate_adjustment(self):
        return Decimal("-50.00")


savings = SavingsAccount("Ali", "2000")
current = CurrentAccount("Maryam", "1000")

savings.deposit("500")
current.withdraw("200")

accounts = [savings, current]

for account in accounts:
    adjustment = account.calculate_adjustment()
    print(account)

    if adjustment > 0:
        print(f"Benefit: {adjustment:.2f} AFN")
    elif adjustment < 0:
        print(f"Fee: {-adjustment:.2f} AFN")
    else:
        print("No fee or benefit.")