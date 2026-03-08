# types.py - Type definitions
from typing import TypedDict, Union

BankResponse = TypedDict('BankResponse', {
    'status': str,
    'balance': Union[float, None],
    'message': Union[str, None]
})

BankRequest = TypedDict('BankRequest', {
    'action': str,
    'account_id': str,
    'account_type': str,
    'amount': float
}, total=False)