#ifndef SERVER_H
#define SERVER_H

#include <string>
#include <thread>
#include <memory>

class BankingServer {
private:
    int port_;
    bool running_;
    std::unique_ptr<std::thread> server_thread_;

    void handle_client(int client_socket);
    std::string process_message(const std::string& message);

public:
    BankingServer(int port = 12345);
    ~BankingServer();
    void start();
    void stop();
};

#endif // SERVER_H