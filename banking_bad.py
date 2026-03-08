# Bad Code Example: Monolithic Banking System
# This is a poorly designed client-server banking application
# Everything is in one file, global variables, no error handling, hardcoded values

import socket
import threading
import time

# Global variables - bad practice
balance = 1000
accounts = {}  # dict of account_id to balance

def handle_client(client_socket):
    global balance, accounts
    while True:
        try:
            data = client_socket.recv(1024).decode('utf-8')
            if not data:
                break
            parts = data.split()
            command = parts[0]
            if command == 'DEPOSIT':
                amount = int(parts[1])
                account_id = parts[2]
                if account_id not in accounts:
                    accounts[account_id] = 0
                accounts[account_id] += amount
                client_socket.send(f"Deposited {amount}. New balance: {accounts[account_id]}".encode('utf-8'))
            elif command == 'WITHDRAW':
                amount = int(parts[1])
                account_id = parts[2]
                if account_id not in accounts:
                    accounts[account_id] = 0
                if accounts[account_id] >= amount:
                    accounts[account_id] -= amount
                    client_socket.send(f"Withdrew {amount}. New balance: {accounts[account_id]}".encode('utf-8'))
                else:
                    client_socket.send("Insufficient funds".encode('utf-8'))
            elif command == 'BALANCE':
                account_id = parts[1]
                if account_id in accounts:
                    client_socket.send(f"Balance: {accounts[account_id]}".encode('utf-8'))
                else:
                    client_socket.send("Account not found".encode('utf-8'))
            else:
                client_socket.send("Invalid command".encode('utf-8'))
        except:
            break
    client_socket.close()

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(('localhost', 12345))
    server.listen(5)
    print("Server started on port 12345")
    while True:
        client_socket, addr = server.accept()
        print(f"Accepted connection from {addr}")
        threading.Thread(target=handle_client, args=(client_socket,)).start()

# Client code mixed in the same file
def client_deposit(amount, account_id):
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(('localhost', 12345))
    client.send(f"DEPOSIT {amount} {account_id}".encode('utf-8'))
    response = client.recv(1024).decode('utf-8')
    print(response)
    client.close()

def client_withdraw(amount, account_id):
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(('localhost', 12345))
    client.send(f"WITHDRAW {amount} {account_id}".encode('utf-8'))
    response = client.recv(1024).decode('utf-8')
    print(response)
    client.close()

def client_balance(account_id):
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(('localhost', 12345))
    client.send(f"BALANCE {account_id}".encode('utf-8'))
    response = client.recv(1024).decode('utf-8')
    print(response)
    client.close()

if __name__ == "__main__":
    # Start server in a thread
    server_thread = threading.Thread(target=start_server)
    server_thread.start()
    time.sleep(1)  # Wait for server to start

    # Simulate client operations
    client_deposit(500, 'user1')
    client_balance('user1')
    client_withdraw(200, 'user1')
    client_balance('user1')
    client_withdraw(2000, 'user1')  # Should fail