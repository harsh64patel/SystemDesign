# commands.py - Command pattern implementations
from abc import ABC, abstractmethod
from interfaces import BankInterface, AccountInterface
from bank_types import BankResponse

class Command(ABC):
    """Base class for command objects."""
    @abstractmethod
    def execute(self) -> BankResponse:
        pass

    @abstractmethod
    def undo(self) -> None:
        pass

    @abstractmethod
    def description(self) -> str:
        """Short human-readable description of the command."""
        pass

class DepositCommand(Command):
    def __init__(self, bank: BankInterface, account_id: str, amount: float):
        self.bank = bank
        self.account_id = account_id
        self.amount = amount
        self.account = None

    def execute(self) -> BankResponse:
        self.account = self.bank.get_account(self.account_id)
        self.account.deposit(self.amount)
        self.bank.save_accounts()
        return {
            'status': 'success',
            'balance': self.account.get_balance(),
            'message': f"Deposited {self.amount} into {self.account_id}"
        }

    def undo(self) -> None:
        if self.account:
            self.account.withdraw(self.amount)
            self.bank.save_accounts()

    def description(self) -> str:
        return f"deposit {self.amount} into {self.account_id}"

class WithdrawCommand(Command):
    def __init__(self, bank: BankInterface, account_id: str, amount: float):
        self.bank = bank
        self.account_id = account_id
        self.amount = amount
        self.account = None

    def execute(self) -> BankResponse:
        self.account = self.bank.get_account(self.account_id)
        self.account.withdraw(self.amount)
        self.bank.save_accounts()
        return {
            'status': 'success',
            'balance': self.account.get_balance(),
            'message': f"Withdrew {self.amount} from {self.account_id}"
        }

    def undo(self) -> None:
        if self.account:
            self.account.deposit(self.amount)
            self.bank.save_accounts()

    def description(self) -> str:
        return f"withdraw {self.amount} from {self.account_id}"

class BalanceCommand(Command):
    def __init__(self, bank: BankInterface, account_id: str):
        self.bank = bank
        self.account_id = account_id

    def execute(self) -> BankResponse:
        account = self.bank.get_account(self.account_id)
        return {
            'status': 'success',
            'balance': account.get_balance(),
            'message': f"Balance for {self.account_id} is {account.get_balance()}"
        }

    def undo(self) -> None:
        # Balance check is read-only, no undo needed
        pass

    def description(self) -> str:
        return f"balance check for {self.account_id}"