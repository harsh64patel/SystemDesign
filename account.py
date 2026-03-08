# account.py - Account-related classes and interfaces
from abc import ABC, abstractmethod
from typing import Optional

class AccountInterface(ABC):
    """Abstract interface for bank accounts."""

    @abstractmethod
    def deposit(self, amount: float) -> bool:
        pass

    @abstractmethod
    def withdraw(self, amount: float) -> bool:
        pass

    @abstractmethod
    def get_balance(self) -> float:
        pass

class BankAccount(AccountInterface):
    def __init__(self, account_id: str, initial_balance: float = 0.0):
        self.account_id = account_id
        self.balance = initial_balance

    def deposit(self, amount: float) -> bool:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount
        return True

    def withdraw(self, amount: float) -> bool:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if self.balance < amount:
            raise ValueError("Insufficient funds")
        self.balance -= amount
        return True

    def get_balance(self) -> float:
        return self.balance

class SavingsAccount(BankAccount):
    def __init__(self, account_id: str, initial_balance: float = 0.0):
        super().__init__(account_id, initial_balance)
        self.interest_rate = 0.01  # simple fixed rate

    def deposit(self, amount: float) -> bool:
        super().deposit(amount)
        # apply interest immediately for demonstration
        self.balance += self.balance * self.interest_rate
        return True