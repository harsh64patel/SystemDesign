# bank.py - Bank class with persistence
import json
import os
from typing import Dict, Optional, Any

from interfaces import BankInterface, AccountInterface
from factory import AccountFactory
from patterns import SingletonMeta
from commands import DepositCommand, WithdrawCommand, BalanceCommand
from bank_types import BankRequest, BankResponse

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

    def save_accounts(self):
        """Save account data to disk."""
        self._save_accounts()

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
            return result
        except ValueError as e:
            return {'status': 'error', 'balance': None, 'message': str(e)}
        except Exception as e:
            return {'status': 'error', 'balance': None, 'message': 'Internal server error'}