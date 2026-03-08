# bank.py - Bank class orchestration
from typing import Callable, Dict, List, Optional

from interfaces import BankInterface, AccountInterface, AccountStoreInterface
from account_store import JsonAccountStore
from factory import AccountFactory
from patterns import SingletonMeta
from commands import Command, DepositCommand, WithdrawCommand, BalanceCommand
from bank_types import BankRequest, BankResponse

class Bank(BankInterface, metaclass=SingletonMeta):
    def __init__(
        self,
        account_store: Optional[AccountStoreInterface] = None,
        account_factory: Optional[Callable[[str, Optional[str]], AccountInterface]] = None,
    ):
        self.accounts: Dict[str, AccountInterface] = {}
        self._command_history: List[Command] = []
        self._redo_history: List[Command] = []
        self._account_store = account_store or JsonAccountStore()
        self._account_factory = account_factory or AccountFactory.create_account
        self._command_builders = {
            'deposit': lambda request: DepositCommand(
                self,
                request['account_id'],
                request.get('amount', 0),
            ),
            'withdraw': lambda request: WithdrawCommand(
                self,
                request['account_id'],
                request.get('amount', 0),
            ),
            'balance': lambda request: BalanceCommand(self, request['account_id']),
        }
        self._load_accounts()

    def _load_accounts(self) -> None:
        """Load account data from store."""
        data = self._account_store.load()
        for account_id, balance in data.items():
            account = self._account_factory(account_id)
            if balance > 0:
                account.deposit(balance)
            self.accounts[account_id] = account

    def _save_accounts(self) -> None:
        """Persist current balances to store."""
        try:
            self._account_store.save(
                {account_id: account.get_balance() for account_id, account in self.accounts.items()}
            )
        except Exception:
            pass

    def get_account(self, account_id: str, account_type: Optional[str] = None) -> AccountInterface:
        if account_id not in self.accounts:
            self.accounts[account_id] = self._account_factory(account_id, account_type)
        return self.accounts[account_id]

    def save_accounts(self):
        """Save account data to disk."""
        self._save_accounts()

    def undo_last(self) -> BankResponse:
        """Undo the last executed command, returning updated balance and a descriptive message."""
        if not self._command_history:
            return {'status': 'error', 'balance': None, 'message': 'No commands to undo'}
        last_cmd = self._command_history.pop()
        last_cmd.undo()
        self._redo_history.append(last_cmd)
        balance = last_cmd.current_balance()
        account_id = last_cmd.affected_account_id()
        if balance is None and account_id:
            balance = self.get_account(account_id).get_balance()
        return {
            'status': 'success',
            'balance': balance,
            'message': f"Undid {last_cmd.description()}"
        }

    def redo_last(self) -> BankResponse:
        """Redo the last undone command, returning the redo result with message."""
        if not self._redo_history:
            return {'status': 'error', 'balance': None, 'message': 'No commands to redo'}
        cmd = self._redo_history.pop()
        result = cmd.execute()
        self._command_history.append(cmd)
        # augment result with a human readable message
        result['message'] = f"Redid {cmd.description()}"
        return result

    def process_request(self, request: BankRequest) -> BankResponse:
        try:
            action = request.get('action')
            account_id = request.get('account_id', '')
            if not action or action not in self._command_builders:
                return {'status': 'error', 'balance': None, 'message': 'Invalid action'}
            if not account_id:
                return {'status': 'error', 'balance': None, 'message': 'account_id is required'}

            cmd = self._command_builders[action](request)

            result = cmd.execute()
            if cmd.is_mutating():
                self._command_history.append(cmd)
                self._redo_history.clear()
            return result
        except ValueError as e:
            return {'status': 'error', 'balance': None, 'message': str(e)}
        except Exception:
            return {'status': 'error', 'balance': None, 'message': 'Internal server error'}
