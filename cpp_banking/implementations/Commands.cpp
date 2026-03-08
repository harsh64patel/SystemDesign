#include "Commands.h"
#include <stdexcept>

DepositCommand::DepositCommand(std::shared_ptr<BankInterface> bank, const std::string& account_id, double amount)
    : bank_(bank), account_id_(account_id), amount_(amount) {}

BankResponse DepositCommand::execute() {
    account_ = bank_->get_account(account_id_);
    account_->deposit(amount_);
    bank_->save_accounts();
    return {"success", account_->get_balance(), "Deposited " + std::to_string(amount_) + " into " + account_id_};
}

void DepositCommand::undo() {
    if (account_) {
        account_->withdraw(amount_);
        bank_->save_accounts();
    }
}

std::string DepositCommand::description() const {
    return "deposit " + std::to_string(amount_) + " into " + account_id_;
}

WithdrawCommand::WithdrawCommand(std::shared_ptr<BankInterface> bank, const std::string& account_id, double amount)
    : bank_(bank), account_id_(account_id), amount_(amount) {}

BankResponse WithdrawCommand::execute() {
    account_ = bank_->get_account(account_id_);
    account_->withdraw(amount_);
    bank_->save_accounts();
    return {"success", account_->get_balance(), "Withdrew " + std::to_string(amount_) + " from " + account_id_};
}

void WithdrawCommand::undo() {
    if (account_) {
        account_->deposit(amount_);
        bank_->save_accounts();
    }
}

std::string WithdrawCommand::description() const {
    return "withdraw " + std::to_string(amount_) + " from " + account_id_;
}

BalanceCommand::BalanceCommand(std::shared_ptr<BankInterface> bank, const std::string& account_id)
    : bank_(bank), account_id_(account_id) {}

BankResponse BalanceCommand::execute() {
    auto account = bank_->get_account(account_id_);
    return {"success", account->get_balance(), "Balance for " + account_id_ + " is " + std::to_string(account->get_balance())};
}

void BalanceCommand::undo() {
    // No-op
}

std::string BalanceCommand::description() const {
    return "balance check for " + account_id_;
}