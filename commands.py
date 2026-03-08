# commands.py - Command pattern implementations
from abc import ABC, abstractmethod
from interfaces import BankInterface, AccountInterface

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