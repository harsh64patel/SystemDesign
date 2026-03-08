import { AccountInterface } from '../interfaces/AccountInterface';

export class BankAccount implements AccountInterface {
    private balance: number;
    private accountId: string;

    constructor(accountId: string) {
        this.accountId = accountId;
        this.balance = 0;
    }

    deposit(amount: number): void {
        if (amount < 0) throw new Error('Deposit amount must be positive');
        this.balance += amount;
    }

    withdraw(amount: number): void {
        if (amount < 0) throw new Error('Withdraw amount must be positive');
        if (amount > this.balance) throw new Error('Insufficient funds');
        this.balance -= amount;
    }

    getBalance(): number {
        return this.balance;
    }

    getAccountId(): string {
        return this.accountId;
    }
}

export class SavingsAccount extends BankAccount {
    private interestRate: number;

    constructor(accountId: string) {
        super(accountId);
        this.interestRate = 0.05;
    }

    applyInterest(): void {
        const interest = this.getBalance() * this.interestRate;
        this.deposit(interest);
    }
}