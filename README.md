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



# SOLID Refactor Reasoning (Python Banking System)

## Why Refactor?
The goal was to keep business logic easy to extend, test, and maintain while reducing coupling between modules.

## S - Single Responsibility Principle (SRP)
- `Bank` now focuses on orchestration of banking actions and command history.
- Persistence responsibilities were moved to `JsonAccountStore`.
- Result: each class has one clear reason to change.

## O - Open/Closed Principle (OCP)
- Replaced action branching growth risk with a command builder registry (`_command_builders`).
- New actions can be added by registering a new command builder instead of rewriting core flow logic.
- Result: behavior is extended with minimal modification to existing code.

## L - Liskov Substitution Principle (LSP)
- `Bank` no longer inspects command internals using `hasattr` checks.
- Base `Command` exposes stable methods (`is_mutating`, `affected_account_id`, `current_balance`) used polymorphically.
- Result: any `Command` subtype can be substituted safely without special-case logic in `Bank`.

## I - Interface Segregation Principle (ISP)
- Added focused `AccountStoreInterface` with only `load()` and `save()`.
- Bank/account interfaces remain separate from storage details.
- Result: consumers depend only on methods they actually need.

## D - Dependency Inversion Principle (DIP)
- `Bank` depends on abstractions (`AccountStoreInterface`) rather than direct file I/O.
- Store and account factory are injected via constructor (with sensible defaults).
- Result: easier unit testing (mock store), lower coupling to infrastructure.

## Practical Outcomes
- Better testability: mock storage and command behavior cleanly.
- Better maintainability: reduced hidden coupling and runtime introspection.
- Better extensibility: adding account types/actions requires fewer edits.
- Cleaner architecture: domain logic and infrastructure concerns are separated.

## Additional Python Best Practices Applied
- Centralized response helpers (success_response / error_response) for consistent API payloads.
- Bank now validates request shape and amount parsing through dedicated builder methods.
- BankingServer now has cleaner lifecycle control with start()/stop(), socket reuse, timeout-based accept loop, and logging.
- BankingClient now uses connection timeouts and context-managed sockets.
- JsonAccountStore now logs load errors and uses atomic save via temp file + os.replace.
- web_server.py now follows app-factory style (create_app) for better testability and dependency injection.

