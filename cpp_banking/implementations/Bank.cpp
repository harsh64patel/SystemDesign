#include "Bank.h"
#include "Factory.h"
#include "Commands.h"
#include <fstream>
#include <iostream>
#include <sstream>
#include <stdexcept>

Bank::Bank() {
    load_accounts();
}

void Bank::load_accounts() {
    std::ifstream file(persist_file_);
    if (!file.is_open()) return;
    std::string line;
    while (std::getline(file, line)) {
        std::istringstream iss(line);
        std::string account_id;
        double balance;
        if (iss >> account_id >> balance) {
            auto account = AccountFactory::create_account(account_id);
            account->deposit(balance);
            accounts_[account_id] = account;
        }
    }
}

void Bank::save_accounts_impl() {
    std::ofstream file(persist_file_);
    if (!file.is_open()) return;
    for (const auto& pair : accounts_) {
        file << pair.first << " " << pair.second->get_balance() << "\n";
    }
}

std::shared_ptr<AccountInterface> Bank::get_account(const std::string& account_id, const std::string& account_type) {
    if (accounts_.find(account_id) == accounts_.end()) {
        accounts_[account_id] = AccountFactory::create_account(account_id, account_type);
    }
    return accounts_[account_id];
}

void Bank::save_accounts() {
    save_accounts_impl();
}

BankResponse Bank::process_request(const BankRequest& request) {
    std::shared_ptr<Command> cmd;
    if (request.action == "deposit") {
        cmd = std::make_shared<DepositCommand>(Singleton<Bank>::get_instance(), request.account_id, request.amount);
    } else if (request.action == "withdraw") {
        cmd = std::make_shared<WithdrawCommand>(Singleton<Bank>::get_instance(), request.account_id, request.amount);
    } else if (request.action == "balance") {
        cmd = std::make_shared<BalanceCommand>(Singleton<Bank>::get_instance(), request.account_id);
    } else {
        return {"error", 0.0, "Invalid action"};
    }

    auto result = cmd->execute();
    if (request.action == "deposit" || request.action == "withdraw") {
        command_history_.push_back(cmd);
        redo_history_.clear();
    }
    return result;
}

BankResponse Bank::undo_last() {
    if (command_history_.empty()) {
        return {"error", 0.0, "No commands to undo"};
    }
    auto last_cmd = command_history_.back();
    command_history_.pop_back();
    last_cmd->undo();
    redo_history_.push_back(last_cmd);

    double bal = 0.0;
    if (last_cmd->description().find("deposit") != std::string::npos || last_cmd->description().find("withdraw") != std::string::npos) {
        auto account = get_account(last_cmd->description().substr(last_cmd->description().find("into ") + 5));
        bal = account->get_balance();
    }
    return {"success", bal, "Undid " + last_cmd->description()};
}

BankResponse Bank::redo_last() {
    if (redo_history_.empty()) {
        return {"error", 0.0, "No commands to redo"};
    }
    auto cmd = redo_history_.back();
    redo_history_.pop_back();
    auto result = cmd->execute();
    command_history_.push_back(cmd);
    result.message = "Redid " + cmd->description();
    return result;
}