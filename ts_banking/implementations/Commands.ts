import { BankInterface, BankResponse } from '../interfaces/BankInterface';
import { AccountInterface } from '../interfaces/AccountInterface';

export abstract class Command {
    abstract execute(): BankResponse;
    abstract undo(): void;
    abstract description(): string;
}

export class DepositCommand extends Command {
    private bank: BankInterface;
    private accountId: string;
    private amount: number;
    private account?: AccountInterface;

    constructor(bank: BankInterface, accountId: string, amount: number) {
        super();
        this.bank = bank;
        this.accountId = accountId;
        this.amount = amount;
    }

    execute(): BankResponse {
        this.account = this.bank.getAccount(this.accountId);
        this.account.deposit(this.amount);
        this.bank.saveAccounts();
        return { status: 'success', balance: this.account.getBalance(), message: `Deposited ${this.amount} into ${this.accountId}` };
    }

    undo(): void {
        if (this.account) {
            this.account.withdraw(this.amount);
            this.bank.saveAccounts();
        }
    }

    description(): string {
        return `deposit ${this.amount} into ${this.accountId}`;
    }
}

export class WithdrawCommand extends Command {
    private bank: BankInterface;
    private accountId: string;
    private amount: number;
    private account?: AccountInterface;

    constructor(bank: BankInterface, accountId: string, amount: number) {
        super();
        this.bank = bank;
        this.accountId = accountId;
        this.amount = amount;
    }

    execute(): BankResponse {
        this.account = this.bank.getAccount(this.accountId);
        this.account.withdraw(this.amount);
        this.bank.saveAccounts();
        return { status: 'success', balance: this.account.getBalance(), message: `Withdrew ${this.amount} from ${this.accountId}` };
    }

    undo(): void {
        if (this.account) {
            this.account.deposit(this.amount);
            this.bank.saveAccounts();
        }
    }

    description(): string {
        return `withdraw ${this.amount} from ${this.accountId}`;
    }
}

export class BalanceCommand extends Command {
    private bank: BankInterface;
    private accountId: string;

    constructor(bank: BankInterface, accountId: string) {
        super();
        this.bank = bank;
        this.accountId = accountId;
    }

    execute(): BankResponse {
        const account = this.bank.getAccount(this.accountId);
        return { status: 'success', balance: account.getBalance(), message: `Balance for ${this.accountId} is ${account.getBalance()}` };
    }

    undo(): void {
        // No-op
    }

    description(): string {
        return `balance check for ${this.accountId}`;
    }
}