#include "Account.h"
#include <stdexcept>

BankAccount::BankAccount(const std::string& account_id) : account_id_(account_id), balance_(0.0) {}

void BankAccount::deposit(double amount) {
    if (amount < 0) throw std::invalid_argument("Deposit amount must be positive");
    balance_ += amount;
}

void BankAccount::withdraw(double amount) {
    if (amount < 0) throw std::invalid_argument("Withdraw amount must be positive");
    if (amount > balance_) throw std::invalid_argument("Insufficient funds");
    balance_ -= amount;
}

double BankAccount::get_balance() const {
    return balance_;
}

std::string BankAccount::get_account_id() const {
    return account_id_;
}

SavingsAccount::SavingsAccount(const std::string& account_id) : BankAccount(account_id), interest_rate_(0.05) {}

void SavingsAccount::apply_interest() {
    double interest = get_balance() * interest_rate_;
    deposit(interest);
}