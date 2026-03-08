# Good Code Example: Refactored Banking System using System Design Principles
# Separation of concerns, encapsulation, proper error handling, modularity

import socket
import threading
import json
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
    def __init__(self):
        self.accounts: Dict[str, BankAccount] = {}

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
                return {'status': 'success', 'balance': account.get_balance()}
            elif action == 'withdraw':
                amount = request.get('amount', 0)
                account.withdraw(amount)
                return {'status': 'success', 'balance': account.get_balance()}
            elif action == 'balance':
                return {'status': 'success', 'balance': account.get_balance()}
            else:
                return {'status': 'error', 'message': 'Invalid action'}
        except ValueError as e:
            return {'status': 'error', 'message': str(e)}
        except Exception as e:
            return {'status': 'error', 'message': 'Internal server error'}