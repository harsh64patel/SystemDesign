# Good Code Example: Refactored Banking System using System Design Principles
# Separation of concerns, encapsulation, proper error handling, modularity

import socket
import threading
import json
import os
from typing import Dict

class BankAccount:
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

class Bank:
    PERSIST_FILE = 'accounts.json'

    def __init__(self):
        self.accounts: Dict[str, BankAccount] = {}
        self._load_accounts()

    def _load_accounts(self):
        """Load account data from disk if present."""
        if os.path.exists(self.PERSIST_FILE):
            try:
                with open(self.PERSIST_FILE, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                for acct_id, bal in data.items():
                    self.accounts[acct_id] = BankAccount(acct_id, bal)
            except Exception:
                # ignore corrupt files; start fresh
                self.accounts = {}

    def _save_accounts(self):
        """Save current account balances to disk."""
        try:
            with open(self.PERSIST_FILE, 'w', encoding='utf-8') as f:
                json.dump({acct: acc.balance for acct, acc in self.accounts.items()}, f)
        except Exception:
            pass

    def get_account(self, account_id: str) -> BankAccount:
        if account_id not in self.accounts:
            self.accounts[account_id] = BankAccount(account_id)
        return self.accounts[account_id]

    def process_request(self, request: dict) -> dict:
        try:
            action = request.get('action')
            account_id = request.get('account_id')
            account = self.get_account(account_id)

            if action == 'deposit':
                amount = request.get('amount', 0)
                account.deposit(amount)
                self._save_accounts()
                return {'status': 'success', 'balance': account.get_balance()}
            elif action == 'withdraw':
                amount = request.get('amount', 0)
                account.withdraw(amount)
                self._save_accounts()
                return {'status': 'success', 'balance': account.get_balance()}
            elif action == 'balance':
                return {'status': 'success', 'balance': account.get_balance()}
            else:
                return {'status': 'error', 'message': 'Invalid action'}
        except ValueError as e:
            return {'status': 'error', 'message': str(e)}
        except Exception as e:
            return {'status': 'error', 'message': 'Internal server error'}