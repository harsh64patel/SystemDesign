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
- `bank_account.py`: Domain logic for bank accounts
- `server.py`: Server implementation
- `client.py`: Client implementation

#### To Run (CLI version):
1. Start the server: `python server.py`
2. In another terminal, run the client: `python client.py`

#### To Run (Browser/Web UI):
1. Install Flask with `pip install flask`.
2. Start the web server: `python web_server.py`
3. Open your browser at `http://localhost:5000` and use the form to send requests.

The web interface sends JSON to `/api` which is processed by the same `Bank` logic used by the socket server.
### Key Improvements:
1. **Single Responsibility Principle**: Each class has one job
2. **Encapsulation**: Data and methods are bundled together
3. **Error Handling**: Proper validation and exception handling
4. **Scalability**: Easy to add more features or accounts
5. **Maintainability**: Code is organized and readable
6. **Testability**: Components can be tested independently
7. **Persistence**: Account balances are stored in `accounts.json` so data survives server restarts

