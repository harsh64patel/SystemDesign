# client.py - Client component
import json
import logging
import socket
from typing import Optional

from bank_types import BankRequest, BankResponse, error_response

LOGGER = logging.getLogger(__name__)


class BankingClient:
    def __init__(self, host: str = "localhost", port: int = 12346, timeout: float = 5.0):
        self.host = host
        self.port = port
        self.timeout = timeout

    def send_request(self, request: BankRequest) -> BankResponse:
        try:
            with socket.create_connection((self.host, self.port), timeout=self.timeout) as client_socket:
                client_socket.sendall(json.dumps(request).encode("utf-8"))
                response_data = client_socket.recv(1024)
            return json.loads(response_data.decode("utf-8"))
        except (TimeoutError, socket.timeout):
            return error_response("Request timed out")
        except OSError as error:
            return error_response(f"Connection error: {error}")
        except json.JSONDecodeError:
            LOGGER.warning("Received non-JSON response from server")
            return error_response("Invalid response from server")

    def deposit(self, account_id: str, amount: float) -> BankResponse:
        request: BankRequest = {
            "action": "deposit",
            "account_id": account_id,
            "amount": amount,
        }
        return self.send_request(request)

    def withdraw(self, account_id: str, amount: float) -> BankResponse:
        request: BankRequest = {
            "action": "withdraw",
            "account_id": account_id,
            "amount": amount,
        }
        return self.send_request(request)

    def get_balance(self, account_id: str) -> BankResponse:
        request: BankRequest = {
            "action": "balance",
            "account_id": account_id,
        }
        return self.send_request(request)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    client = BankingClient()

    print("Depositing 500 to user1:")
    print(client.deposit("user1", 500))

    print("\nGetting balance for user1:")
    print(client.get_balance("user1"))

    print("\nWithdrawing 200 from user1:")
    print(client.withdraw("user1", 200))

    print("\nGetting balance for user1:")
    print(client.get_balance("user1"))

    print("\nTrying to withdraw 2000 from user1 (should fail):")
    print(client.withdraw("user1", 2000))