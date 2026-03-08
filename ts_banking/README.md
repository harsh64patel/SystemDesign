# TypeScript Banking System

This is a TypeScript implementation of the banking system, mirroring the Python and C++ versions with design patterns, interfaces, and networking.

## Structure

- `interfaces/`: TypeScript interfaces (AccountInterface.ts, BankInterface.ts)
- `implementations/`: Classes implementing the interfaces
  - Account.ts: BankAccount, SavingsAccount
  - Bank.ts: Bank with Singleton, persistence, undo/redo
  - Commands.ts: Command pattern
  - Factory.ts: AccountFactory
  - Patterns.ts: Singleton base (though Bank uses static instance)
  - Server.ts: Net-based socket server
  - Client.ts: Net-based socket client
  - WebServer.ts: HTTP web server
- `main.ts`: Example usage
- `package.json`: Node.js dependencies
- `tsconfig.json`: TypeScript config

## Key TypeScript Features

- Interfaces for contracts
- Classes with implements
- Static methods for Singleton
- Modules with import/export
- Type safety with generics
- Async/await for networking

## Building and Running

1. Install dependencies: `npm install`
2. Build: `npm run build`
3. Run: `npm start`

Uses Node.js for networking and file I/O.