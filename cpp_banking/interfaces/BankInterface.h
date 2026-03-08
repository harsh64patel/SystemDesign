#ifndef BANK_INTERFACE_H
#define BANK_INTERFACE_H

#include "AccountInterface.h"
#include <string>
#include <memory>

struct BankRequest {
    std::string action;
    std::string account_id;
    double amount = 0.0;
    std::string account_type;
};

struct BankResponse {
    std::string status;
    double balance = 0.0;
    std::string message;
};

class BankInterface {
public:
    virtual ~BankInterface() = default;
    virtual std::shared_ptr<AccountInterface> get_account(const std::string& account_id, const std::string& account_type = "") = 0;
    virtual void save_accounts() = 0;
    virtual BankResponse process_request(const BankRequest& request) = 0;
    virtual BankResponse undo_last() = 0;
    virtual BankResponse redo_last() = 0;
};

#endif // BANK_INTERFACE_H