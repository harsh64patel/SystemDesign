#include "Server.h"
#include "Bank.h"
#include <iostream>
#include <sstream>
#include <cstring>
#ifdef _WIN32
#include <winsock2.h>
#include <ws2tcpip.h>
#pragma comment(lib, "ws2_32.lib")
#else
#include <sys/socket.h>
#include <netinet/in.h>
#include <unistd.h>
#endif

BankingServer::BankingServer(int port) : port_(port), running_(false) {}

BankingServer::~BankingServer() {
    stop();
}

void BankingServer::start() {
    running_ = true;
    server_thread_ = std::make_unique<std::thread>([this]() {
        // Simplified socket server code
        // Initialize Winsock on Windows
#ifdef _WIN32
        WSADATA wsaData;
        WSAStartup(MAKEWORD(2, 2), &wsaData);
#endif

        int server_fd = socket(AF_INET, SOCK_STREAM, 0);
        sockaddr_in address;
        address.sin_family = AF_INET;
        address.sin_addr.s_addr = INADDR_ANY;
        address.sin_port = htons(port_);

        bind(server_fd, (struct sockaddr*)&address, sizeof(address));
        listen(server_fd, 3);

        while (running_) {
            int client_socket = accept(server_fd, nullptr, nullptr);
            if (client_socket >= 0) {
                std::thread(&BankingServer::handle_client, this, client_socket).detach();
            }
        }

#ifdef _WIN32
        closesocket(server_fd);
        WSACleanup();
#else
        close(server_fd);
#endif
    });
}

void BankingServer::stop() {
    running_ = false;
    if (server_thread_ && server_thread_->joinable()) {
        server_thread_->join();
    }
}

void BankingServer::handle_client(int client_socket) {
    char buffer[1024] = {0};
    recv(client_socket, buffer, 1024, 0);
    std::string response = process_message(buffer);
    send(client_socket, response.c_str(), response.size(), 0);
#ifdef _WIN32
    closesocket(client_socket);
#else
    close(client_socket);
#endif
}

std::string BankingServer::process_message(const std::string& message) {
    // Parse JSON-like message, e.g., {"action":"deposit","account_id":"123","amount":100}
    // For simplicity, assume simple format
    BankRequest req;
    // Parse logic here...
    auto bank = Bank::get_instance();
    auto resp = bank->process_request(req);
    return "Status: " + resp.status + ", Balance: " + std::to_string(resp.balance) + ", Message: " + resp.message;
}