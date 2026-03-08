# account.py - Account classes
from interfaces import AccountInterface


def _validate_positive_amount(amount: float, operation: str) -> None:
    if amount <= 0:
        raise ValueError(f"{operation} amount must be positive")


class BankAccount(AccountInterface):
    def __init__(self, account_id: str, initial_balance: float = 0.0):
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative")
        self.account_id = account_id
        self._balance = initial_balance

    def deposit(self, amount: float) -> bool:
        _validate_positive_amount(amount, "Deposit")
        self._balance += amount
        return True

    def withdraw(self, amount: float) -> bool:
        _validate_positive_amount(amount, "Withdrawal")
        if self._balance < amount:
            raise ValueError("Insufficient funds")
        self._balance -= amount
        return True

    def get_balance(self) -> float:
        return self._balance


class SavingsAccount(BankAccount):
    def __init__(self, account_id: str, initial_balance: float = 0.0, interest_rate: float = 0.01):
        super().__init__(account_id, initial_balance)
        self.interest_rate = interest_rate

    def deposit(self, amount: float) -> bool:
        super().deposit(amount)
        # Apply interest after a successful deposit.
        self._balance += self._balance * self.interest_rate
        return True