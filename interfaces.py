# interfaces.py - Abstract interfaces for the system
from abc import ABC, abstractmethod
from typing import Dict, Optional

from bank_types import BankRequest, BankResponse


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


class BankInterface(ABC):
    """Abstract interface for bank operations."""

    @abstractmethod
    def get_account(self, account_id: str, account_type: Optional[str] = None) -> AccountInterface:
        pass

    @abstractmethod
    def process_request(self, request: BankRequest) -> BankResponse:
        pass

    @abstractmethod
    def save_accounts(self) -> None:
        """Persist account data."""
        pass


class AccountStoreInterface(ABC):
    """Abstract storage for account balances."""
    # ISP + DIP: keep persistence contract small and independent from bank logic.

    @abstractmethod
    def load(self) -> Dict[str, float]:
        pass

    @abstractmethod
    def save(self, data: Dict[str, float]) -> None:
        pass