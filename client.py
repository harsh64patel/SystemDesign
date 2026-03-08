# client.py - Client component
import socket
import json
from typing import Optional
from bank_types import BankRequest, BankResponse

class BankingClient:
    def __init__(self, host: str = 'localhost', port: int = 12346):
        self.host = host
        self.port = port

    def send_request(self, request: BankRequest) -> BankResponse:
        try:
            client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            client_socket.connect((self.host, self.port))
            client_socket.send(json.dumps(request).encode('utf-8'))
            response_data = client_socket.recv(1024)
            response = json.loads(response_data.decode('utf-8'))
            client_socket.close()
            return response
        except socket.error as e:
            return {'status': 'error', 'message': f'Connection error: {e}'}
        except json.JSONDecodeError:
            return {'status': 'error', 'message': 'Invalid response from server'}

    def deposit(self, account_id: str, amount: float) -> BankResponse:
        request = {
            'action': 'deposit',
            'account_id': account_id,
            'amount': amount
        }
        return self.send_request(request)

    def withdraw(self, account_id: str, amount: float) -> BankResponse:
        request = {
            'action': 'withdraw',
            'account_id': account_id,
            'amount': amount
        }
        return self.send_request(request)

    def get_balance(self, account_id: str) -> BankResponse:
        request = {
            'action': 'balance',
            'account_id': account_id
        }
        return self.send_request(request)

if __name__ == "__main__":
    client = BankingClient()

    # Simulate operations
    print("Depositing 500 to user1:")
    response = client.deposit('user1', 500)
    print(response)

    print("\nGetting balance for user1:")
    response = client.get_balance('user1')
    print(response)

    print("\nWithdrawing 200 from user1:")
    response = client.withdraw('user1', 200)
    print(response)

    print("\nGetting balance for user1:")
    response = client.get_balance('user1')
    print(response)

    print("\nTrying to withdraw 2000 from user1 (should fail):")
    response = client.withdraw('user1', 2000)
    print(response)