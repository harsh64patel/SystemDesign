import { AccountInterface } from './AccountInterface';

export interface BankRequest {
    action: string;
    account_id: string;
    amount?: number;
    account_type?: string;
}

export interface BankResponse {
    status: string;
    balance?: number;
    message?: string;
}

export interface BankInterface {
    getAccount(accountId: string, accountType?: string): AccountInterface;
    saveAccounts(): void;
    processRequest(request: BankRequest): BankResponse;
    undoLast(): BankResponse;
    redoLast(): BankResponse;
}