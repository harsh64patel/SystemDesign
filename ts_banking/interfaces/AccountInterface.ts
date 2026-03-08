export interface AccountInterface {
    deposit(amount: number): void;
    withdraw(amount: number): void;
    getBalance(): number;
    getAccountId(): string;
}