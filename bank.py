# bank.py - Bank class with persistence
import json
import os
from typing import Dict, Optional

from interfaces import BankInterface, AccountInterface
from factory import AccountFactory
from patterns import SingletonMeta
from commands import DepositCommand, WithdrawCommand, BalanceCommand
from bank_types import BankRequest, BankResponse

class Bank(BankInterface, metaclass=SingletonMeta):
    PERSIST_FILE = 'accounts.json'

    def __init__(self):
        self.accounts: Dict[str, AccountInterface] = {}
        self._command_history = []
        self._redo_history = []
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
        # determine balance after undo by querying bank if needed
        bal = None
        if hasattr(last_cmd, 'account') and getattr(last_cmd, 'account') is not None:
            try:
                bal = last_cmd.account.get_balance()  # type: ignore[attr-defined]
            except Exception:
                bal = None
        else:
            # fallback: attempt to get from bank using account_id attribute
            if hasattr(last_cmd, 'account_id'):
                try:
                    bal = self.get_account(last_cmd.account_id).get_balance()
                except Exception:
                    bal = None
        return {
            'status': 'success',
            'balance': bal,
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
                return {'status': 'error', 'balance': None, 'message': 'Invalid action'}

            result = cmd.execute()
            # record only mutating commands (deposit/withdraw)
            if action in ('deposit', 'withdraw'):
                self._command_history.append(cmd)
                # clear redo history on new action
                self._redo_history.clear()
            return result
        except ValueError as e:
            return {'status': 'error', 'balance': None, 'message': str(e)}
        except Exception as e:
            return {'status': 'error', 'balance': None, 'message': 'Internal server error'}