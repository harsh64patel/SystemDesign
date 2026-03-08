#include "Factory.h"
#include "Account.h"

std::shared_ptr<AccountInterface> AccountFactory::create_account(const std::string& account_id, const std::string& account_type) {
    if (account_type == "savings") {
        return std::make_shared<SavingsAccount>(account_id);
    } else {
        return std::make_shared<BankAccount>(account_id);
    }
}