#ifndef CLIENT_H
#define CLIENT_H

#include <string>

class BankingClient {
private:
    std::string host_;
    int port_;

public:
    BankingClient(const std::string& host = "127.0.0.1", int port = 12345);
    std::string send_request(const std::string& message);
    std::string deposit(const std::string& account_id, double amount);
    std::string withdraw(const std::string& account_id, double amount);
    std::string get_balance(const std::string& account_id);
};

#endif // CLIENT_H