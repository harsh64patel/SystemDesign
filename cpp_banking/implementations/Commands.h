#ifndef COMMANDS_H
#define COMMANDS_H

#include "../interfaces/BankInterface.h"
#include "../interfaces/AccountInterface.h"
#include <memory>
#include <string>

class Command {
public:
    virtual ~Command() = default;
    virtual BankResponse execute() = 0;
    virtual void undo() = 0;
    virtual std::string description() const = 0;
};

class DepositCommand : public Command {
private:
    std::shared_ptr<BankInterface> bank_;
    std::string account_id_;
    double amount_;
    std::shared_ptr<AccountInterface> account_;

public:
    DepositCommand(std::shared_ptr<BankInterface> bank, const std::string& account_id, double amount);
    BankResponse execute() override;
    void undo() override;
    std::string description() const override;
};

class WithdrawCommand : public Command {
private:
    std::shared_ptr<BankInterface> bank_;
    std::string account_id_;
    double amount_;
    std::shared_ptr<AccountInterface> account_;

public:
    WithdrawCommand(std::shared_ptr<BankInterface> bank, const std::string& account_id, double amount);
    BankResponse execute() override;
    void undo() override;
    std::string description() const override;
};

class BalanceCommand : public Command {
private:
    std::shared_ptr<BankInterface> bank_;
    std::string account_id_;

public:
    BalanceCommand(std::shared_ptr<BankInterface> bank, const std::string& account_id);
    BankResponse execute() override;
    void undo() override;
    std::string description() const override;
};

#endif // COMMANDS_H