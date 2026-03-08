import { BankInterface, BankRequest, BankResponse } from '../interfaces/BankInterface';
import { AccountInterface } from '../interfaces/AccountInterface';
import { AccountFactory } from './Factory';
import { DepositCommand, WithdrawCommand, BalanceCommand, Command } from './Commands';
import * as fs from 'fs';

export class Bank implements BankInterface {
    private static instance: Bank;
    private accounts: Map<string, AccountInterface> = new Map();
    private commandHistory: Command[] = [];
    private redoHistory: Command[] = [];
    private persistFile: string = 'accounts.json';

    private constructor() {
        this.loadAccounts();
    }

    public static getInstance(): Bank {
        if (!Bank.instance) {
            Bank.instance = new Bank();
        }
        return Bank.instance;
    }

    private loadAccounts(): void {
        if (fs.existsSync(this.persistFile)) {
            try {
                const data = fs.readFileSync(this.persistFile, 'utf-8');
                const parsed = JSON.parse(data);
                for (const [id, bal] of Object.entries(parsed)) {
                    const account = AccountFactory.createAccount(id as string);
                    account.deposit(bal as number);
                    this.accounts.set(id as string, account);
                }
            } catch (e) {
                this.accounts = new Map();
            }
        }
    }

    private saveAccountsImpl(): void {
        const data: { [key: string]: number } = {};
        for (const [id, acc] of this.accounts) {
            data[id] = acc.getBalance();
        }
        fs.writeFileSync(this.persistFile, JSON.stringify(data));
    }

    getAccount(accountId: string, accountType: string = 'bank'): AccountInterface {
        if (!this.accounts.has(accountId)) {
            this.accounts.set(accountId, AccountFactory.createAccount(accountId, accountType));
        }
        return this.accounts.get(accountId)!;
    }

    saveAccounts(): void {
        this.saveAccountsImpl();
    }

    processRequest(request: BankRequest): BankResponse {
        let cmd: Command;
        if (request.action === 'deposit') {
            cmd = new DepositCommand(this, request.account_id, request.amount || 0);
        } else if (request.action === 'withdraw') {
            cmd = new WithdrawCommand(this, request.account_id, request.amount || 0);
        } else if (request.action === 'balance') {
            cmd = new BalanceCommand(this, request.account_id);
        } else {
            return { status: 'error', message: 'Invalid action' };
        }

        const result = cmd.execute();
        if (request.action === 'deposit' || request.action === 'withdraw') {
            this.commandHistory.push(cmd);
            this.redoHistory = [];
        }
        return result;
    }

    undoLast(): BankResponse {
        if (this.commandHistory.length === 0) {
            return { status: 'error', message: 'No commands to undo' };
        }
        const lastCmd = this.commandHistory.pop()!;
        lastCmd.undo();
        this.redoHistory.push(lastCmd);

        let bal = 0;
        if (lastCmd.description().includes('deposit') || lastCmd.description().includes('withdraw')) {
            const accountId = lastCmd.description().split(' ')[2]; // crude parse
            bal = this.getAccount(accountId).getBalance();
        }
        return { status: 'success', balance: bal, message: `Undid ${lastCmd.description()}` };
    }

    redoLast(): BankResponse {
        if (this.redoHistory.length === 0) {
            return { status: 'error', message: 'No commands to redo' };
        }
        const cmd = this.redoHistory.pop()!;
        const result = cmd.execute();
        this.commandHistory.push(cmd);
        result.message = `Redid ${cmd.description()}`;
        return result;
    }
}