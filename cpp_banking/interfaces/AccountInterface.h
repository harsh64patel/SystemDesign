#ifndef ACCOUNT_INTERFACE_H
#define ACCOUNT_INTERFACE_H

#include <string>

class AccountInterface {
public:
    virtual ~AccountInterface() = default;
    virtual void deposit(double amount) = 0;
    virtual void withdraw(double amount) = 0;
    virtual double get_balance() const = 0;
    virtual std::string get_account_id() const = 0;
};

#endif // ACCOUNT_INTERFACE_H