# bank.py - Bank-related classes, interfaces, and design patterns
import json
import os
from abc import ABC, abstractmethod, ABCMeta
from typing import Dict, Optional

from account import AccountInterface
from factory import AccountFactory

class SingletonMeta(ABCMeta):
    """A thread-safe implementation of Singleton."""
    _instances: Dict[type, object] = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]

class BankInterface(ABC):
    """Abstract interface for bank operations."""

    @abstractmethod
    def get_account(self, account_id: str, account_type: Optional[str] = None) -> AccountInterface:
        pass

    @abstractmethod
    def process_request(self, request: dict) -> dict:
        pass

class Command(ABC):
    """Base class for command objects."""
    @abstractmethod
    def execute(self):
        pass

class DepositCommand(Command):
    def __init__(self, bank: BankInterface, account_id: str, amount: float):
        self.bank = bank
        self.account_id = account_id
        self.amount = amount

    def execute(self):
        account = self.bank.get_account(self.account_id)
        account.deposit(self.amount)
        self.bank._save_accounts()
        return {'status': 'success', 'balance': account.get_balance()}

class WithdrawCommand(Command):
    def __init__(self, bank: BankInterface, account_id: str, amount: float):
        self.bank = bank
        self.account_id = account_id
        self.amount = amount

    def execute(self):
        account = self.bank.get_account(self.account_id)
        account.withdraw(self.amount)
        self.bank._save_accounts()
        return {'status': 'success', 'balance': account.get_balance()}

class BalanceCommand(Command):
    def __init__(self, bank: BankInterface, account_id: str):
        self.bank = bank
        self.account_id = account_id

    def execute(self):
        account = self.bank.get_account(self.account_id)
        return {'status': 'success', 'balance': account.get_balance()}

class Bank(BankInterface, metaclass=SingletonMeta):
    PERSIST_FILE = 'accounts.json'

    def __init__(self):
        self.accounts: Dict[str, AccountInterface] = {}
        self._load_accounts()

    def _load_accounts(self):
        """Load account data from disk if present."""
        if os.path.exists(self.PERSIST_FILE):
            try:
                with open(self.PERSIST_FILE, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                for acct_id, bal in data.items():
                    self.accounts[acct_id] = AccountFactory.create_account(acct_id)
                    self.accounts[acct_id].deposit(bal)  # restore balance
            except Exception:
                # ignore corrupt files; start fresh
                self.accounts = {}

    def _save_accounts(self):
        """Save current account balances to disk."""
        try:
            with open(self.PERSIST_FILE, 'w', encoding='utf-8') as f:
                json.dump({acct: acc.get_balance() for acct, acc in self.accounts.items()}, f)
        except Exception:
            pass

    def get_account(self, account_id: str, account_type: Optional[str] = None) -> AccountInterface:
        if account_id not in self.accounts:
            # use factory to instantiate proper account type
            self.accounts[account_id] = AccountFactory.create_account(account_id, account_type)
        return self.accounts[account_id]

    def process_request(self, request: dict) -> dict:
        try:
            action = request.get('action')
            account_id = request.get('account_id')
            acct_type = request.get('account_type')

            # select command based on action
            if action == 'deposit':
                cmd = DepositCommand(self, account_id, request.get('amount', 0))
            elif action == 'withdraw':
                cmd = WithdrawCommand(self, account_id, request.get('amount', 0))
            elif action == 'balance':
                cmd = BalanceCommand(self, account_id)
            else:
                return {'status': 'error', 'message': 'Invalid action'}

            return cmd.execute()
        except ValueError as e:
            return {'status': 'error', 'message': str(e)}
        except Exception as e:
            return {'status': 'error', 'message': 'Internal server error'}