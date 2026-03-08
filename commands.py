# commands.py - Command pattern implementations
from abc import ABC, abstractmethod
from typing import Dict, Any
from interfaces import BankInterface, AccountInterface
from bank_types import BankResponse

class Command(ABC):
    """Base class for command objects."""
    @abstractmethod
    def execute(self) -> BankResponse:
        pass

class DepositCommand(Command):
    def __init__(self, bank: BankInterface, account_id: str, amount: float):
        self.bank = bank
        self.account_id = account_id
        self.amount = amount

    def execute(self) -> BankResponse:
        account = self.bank.get_account(self.account_id)
        account.deposit(self.amount)
        self.bank.save_accounts()
        return {'status': 'success', 'balance': account.get_balance(), 'message': None}

class WithdrawCommand(Command):
    def __init__(self, bank: BankInterface, account_id: str, amount: float):
        self.bank = bank
        self.account_id = account_id
        self.amount = amount

    def execute(self) -> BankResponse:
        account = self.bank.get_account(self.account_id)
        account.withdraw(self.amount)
        self.bank.save_accounts()
        return {'status': 'success', 'balance': account.get_balance(), 'message': None}

class BalanceCommand(Command):
    def __init__(self, bank: BankInterface, account_id: str):
        self.bank = bank
        self.account_id = account_id

    def execute(self) -> BankResponse:
        account = self.bank.get_account(self.account_id)
        return {'status': 'success', 'balance': account.get_balance(), 'message': None}