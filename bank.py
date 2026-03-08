# bank.py - Bank class orchestration
import logging
from typing import Callable, Dict, List, Optional

from account_store import JsonAccountStore
from bank_types import BankRequest, BankResponse, error_response
from commands import BalanceCommand, Command, DepositCommand, WithdrawCommand
from factory import AccountFactory
from interfaces import AccountInterface, AccountStoreInterface, BankInterface
from patterns import SingletonMeta

LOGGER = logging.getLogger(__name__)
CommandBuilder = Callable[[BankRequest], Command]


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
        # OCP: actions can be extended via register_command without changing process_request.
        self._command_builders: Dict[str, CommandBuilder] = {
            "deposit": self._build_deposit_command,
            "withdraw": self._build_withdraw_command,
            "balance": self._build_balance_command,
        }
        self._load_accounts()

    def register_command(self, action: str, builder: CommandBuilder) -> None:
        self._command_builders[action] = builder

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
        self._account_store.save(
            {account_id: account.get_balance() for account_id, account in self.accounts.items()}
        )

    def get_account(self, account_id: str, account_type: Optional[str] = None) -> AccountInterface:
        if account_id not in self.accounts:
            self.accounts[account_id] = self._account_factory(account_id, account_type)
        return self.accounts[account_id]

    def save_accounts(self) -> None:
        """Save account data to store."""
        self._save_accounts()

    def undo_last(self) -> BankResponse:
        """Undo the last executed command and return updated state."""
        if not self._command_history:
            return error_response("No commands to undo")

        last_cmd = self._command_history.pop()
        last_cmd.undo()
        self._redo_history.append(last_cmd)

        balance = last_cmd.current_balance()
        account_id = last_cmd.affected_account_id()
        if balance is None and account_id:
            balance = self.get_account(account_id).get_balance()

        return {
            "status": "success",
            "balance": balance,
            "message": f"Undid {last_cmd.description()}",
        }

    def redo_last(self) -> BankResponse:
        """Redo the last undone command and return updated state."""
        if not self._redo_history:
            return error_response("No commands to redo")

        cmd = self._redo_history.pop()
        result = cmd.execute()
        self._command_history.append(cmd)
        result["message"] = f"Redid {cmd.description()}"
        return result

    def process_request(self, request: BankRequest) -> BankResponse:
        try:
            action = request.get("action")
            account_id = request.get("account_id", "")
            if not action or action not in self._command_builders:
                return error_response("Invalid action")
            if not account_id:
                return error_response("account_id is required")

            cmd = self._command_builders[action](request)
            result = cmd.execute()
            if cmd.is_mutating():
                self._command_history.append(cmd)
                self._redo_history.clear()
            return result
        except ValueError as error:
            return error_response(str(error))
        except Exception as error:
            LOGGER.exception("Unhandled error while processing request: %s", error)
            return error_response("Internal server error")

    def _build_deposit_command(self, request: BankRequest) -> Command:
        return DepositCommand(self, request["account_id"], self._parse_amount(request))

    def _build_withdraw_command(self, request: BankRequest) -> Command:
        return WithdrawCommand(self, request["account_id"], self._parse_amount(request))

    def _build_balance_command(self, request: BankRequest) -> Command:
        return BalanceCommand(self, request["account_id"])

    @staticmethod
    def _parse_amount(request: BankRequest) -> float:
        raw_amount = request.get("amount")
        if raw_amount is None:
            raise ValueError("amount is required for this action")
        try:
            amount = float(raw_amount)
        except (TypeError, ValueError) as error:
            raise ValueError("amount must be a valid number") from error
        return amount