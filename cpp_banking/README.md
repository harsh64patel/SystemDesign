# C++ Banking System

This is a C++ implementation of the banking system, mirroring the Python version with design patterns, interfaces, and networking.

## Structure

- `interfaces/`: Abstract interfaces (AccountInterface.h, BankInterface.h)
- `implementations/`: Concrete classes and implementations
  - Account.h/cpp: BankAccount, SavingsAccount
  - Bank.h/cpp: Bank with Singleton, persistence, undo/redo
  - Factory.h/cpp: AccountFactory
  - Commands.h/cpp: Command pattern
  - Patterns.h: Singleton template
  - Server.h/cpp: Socket server
  - Client.h/cpp: Socket client
  - WebServer.h/cpp: Simple HTTP web server
- `main.cpp`: Example usage

## Key Differences from Python

- Interfaces: Pure virtual classes
- Singleton: Template-based
- Persistence: Simple text file (account_id balance)
- Networking: Raw sockets (Winsock on Windows)
- Web Server: Basic HTTP implementation (no Flask equivalent)
- Memory: Manual management with smart pointers

## Building

Compile with C++11 or later, link with Winsock on Windows.

Example: `g++ -std=c++11 main.cpp implementations/*.cpp -o banking` (on Linux/Mac, adjust for Windows)