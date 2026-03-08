#ifndef ACCOUNT_H
#define ACCOUNT_H

#include "../interfaces/AccountInterface.h"
#include <string>

class BankAccount : public AccountInterface {
private:
    std::string account_id_;
    double balance_;

public:
    BankAccount(const std::string& account_id);
    void deposit(double amount) override;
    void withdraw(double amount) override;
    double get_balance() const override;
    std::string get_account_id() const override;
};

class SavingsAccount : public BankAccount {
private:
    double interest_rate_;

public:
    SavingsAccount(const std::string& account_id);
    void apply_interest();
};

#endif // ACCOUNT_H