#ifndef BANK_H
#define BANK_H

#include "../interfaces/BankInterface.h"
#include "Patterns.h"
#include <unordered_map>
#include <vector>
#include <memory>
#include <string>

class Bank : public BankInterface, public Singleton<Bank> {
private:
    std::unordered_map<std::string, std::shared_ptr<AccountInterface>> accounts_;
    std::vector<std::shared_ptr<Command>> command_history_;
    std::vector<std::shared_ptr<Command>> redo_history_;
    const std::string persist_file_ = "accounts.json";

    void load_accounts();
    void save_accounts_impl();

    friend class Singleton<Bank>;

public:
    Bank();
    std::shared_ptr<AccountInterface> get_account(const std::string& account_id, const std::string& account_type = "") override;
    void save_accounts() override;
    BankResponse process_request(const BankRequest& request) override;
    BankResponse undo_last() override;
    BankResponse redo_last() override;
};

#endif // BANK_H