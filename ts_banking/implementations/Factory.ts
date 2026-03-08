import { AccountInterface } from '../interfaces/AccountInterface';
import { BankAccount, SavingsAccount } from './Account';

export class AccountFactory {
    static createAccount(accountId: string, accountType: string = 'bank'): AccountInterface {
        if (accountType === 'savings') {
            return new SavingsAccount(accountId);
        } else {
            return new BankAccount(accountId);
        }
    }
}