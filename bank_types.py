# types.py - Type definitions
from typing import Optional, TypedDict


class BankResponse(TypedDict):
    status: str
    balance: Optional[float]
    message: Optional[str]


class BankRequest(TypedDict, total=False):
    action: str
    account_id: str
    account_type: str
    amount: float


def success_response(message: str, balance: Optional[float] = None) -> BankResponse:
    """Build a consistent success response payload."""
    return {"status": "success", "balance": balance, "message": message}


def error_response(message: str, balance: Optional[float] = None) -> BankResponse:
    """Build a consistent error response payload."""
    return {"status": "error", "balance": balance, "message": message}