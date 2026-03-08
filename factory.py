# factory.py - Factory pattern for creating accounts
from typing import Optional
from interfaces import AccountInterface
from account import BankAccount, SavingsAccount

class AccountFactory:
    """Factory that creates different account types."""

    @staticmethod
    def create_account(account_id: str, account_type: Optional[str] = None) -> AccountInterface:
        if account_type == 'savings':
            return SavingsAccount(account_id)
        # default to standard account
        return BankAccount(account_id)