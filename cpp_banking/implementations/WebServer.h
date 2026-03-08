#ifndef WEBSERVER_H
#define WEBSERVER_H

#include <string>
#include <thread>
#include <memory>

class BankingWebServer {
private:
    int port_;
    bool running_;
    std::unique_ptr<std::thread> server_thread_;

    void handle_client(int client_socket);
    std::string process_http_request(const std::string& request);

public:
    BankingWebServer(int port = 8080);
    ~BankingWebServer();
    void start();
    void stop();
};

#endif // WEBSERVER_H