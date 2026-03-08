# SystemDesign
This repo is for System Design concepts

## Banking System Example

This repository demonstrates the evolution from bad code to good code using system design principles in a client-server banking application.

### Bad Code (`banking_bad.py`)
- Monolithic: Everything in one file
- Global variables for state management
- No encapsulation or classes
- Poor error handling
- Hardcoded values
- Mixed client and server logic

Run with: `python banking_bad.py`

### Good Code
- **Separation of Concerns**: Separate files for account logic, server, and client
- **Encapsulation**: `BankAccount` class with proper methods
- **Error Handling**: Proper exception handling and validation
- **Modularity**: `Bank` class manages accounts, `BankingServer` handles connections, `BankingClient` handles requests
- **JSON Communication**: Structured data exchange between client and server

#### Files:
- `account.py`: Account interfaces and implementations (BankAccount, SavingsAccount, AccountFactory)
- `bank.py`: Bank interface and implementation with Command pattern
- `server.py`: Socket-based server
- `client.py`: Socket-based client
- `web_server.py`: Flask web server
- `templates/index.html`: Web UI template

#### To Run (CLI version):
1. Start the server: `python server.py`
2. In another terminal, run the client: `python client.py`

#### To Run (Browser/Web UI):
1. Install Flask with `pip install flask`.
2. Start the web server: `python web_server.py`
3. Open your browser at `http://localhost:5000` and use the form to send requests.

The web interface sends JSON to `/api` which is processed by the same `Bank` logic used by the socket server.
### Design Patterns Applied:
1. **Singleton**: Bank class ensures only one instance exists
2. **Command**: DepositCommand, WithdrawCommand, BalanceCommand encapsulate operations
3. **Factory**: AccountFactory creates different account types (BankAccount, SavingsAccount)
4. **Abstract Factory/Strategy**: AccountInterface allows different account behaviors
5. **Interface Segregation**: Separate interfaces for Account and Bank operations
8. **Design Patterns Demonstrated:**
   - **Singleton** (`Bank`) ensures one shared instance
   - **Factory** (`AccountFactory`) for creating account types
   - **Command** (`DepositCommand`, etc.) encapsulates requests as objects
   - (Patterns such as Strategy or Observer could be added for interest policies or event notifications)

