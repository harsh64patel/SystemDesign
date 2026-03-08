# server.py - Server component
import socket
import threading
import json
from typing import Optional
from bank import Bank
from bank_types import BankRequest, BankResponse

class BankingServer:
    def __init__(self, host: str = 'localhost', port: int = 12346):
        self.host = host
        self.port = port
        self.bank = Bank()
        self.server_socket: Optional[socket.socket] = None

    def start(self):
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.bind((self.host, self.port))
        self.server_socket.listen(5)
        print(f"Server started on {self.host}:{self.port}")

        while True:
            client_socket, addr = self.server_socket.accept()
            print(f"Accepted connection from {addr}")
            client_thread = threading.Thread(target=self.handle_client, args=(client_socket,))
            client_thread.start()

    def handle_client(self, client_socket: socket.socket):
        try:
            while True:
                data = client_socket.recv(1024)
                if not data:
                    break
                request: BankRequest = json.loads(data.decode('utf-8'))
                response: BankResponse = self.bank.process_request(request)
                client_socket.send(json.dumps(response).encode('utf-8'))
        except json.JSONDecodeError:
            error_response: BankResponse = {'status': 'error', 'balance': None, 'message': 'Invalid JSON'}
            client_socket.send(json.dumps(error_response).encode('utf-8'))
        except Exception as e:
            print(f"Error handling client: {e}")
        finally:
            client_socket.close()

if __name__ == "__main__":
    server = BankingServer()
    server.start()