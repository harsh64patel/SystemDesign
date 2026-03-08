#ifndef FACTORY_H
#define FACTORY_H

#include "../interfaces/AccountInterface.h"
#include <memory>
#include <string>

class AccountFactory {
public:
    static std::shared_ptr<AccountInterface> create_account(const std::string& account_id, const std::string& account_type = "bank");
};

#endif // FACTORY_H