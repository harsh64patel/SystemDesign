#include "WebServer.h"
#include "Bank.h"
#include <iostream>
#include <sstream>
#include <regex>
#ifdef _WIN32
#include <winsock2.h>
#include <ws2tcpip.h>
#pragma comment(lib, "ws2_32.lib")
#else
#include <sys/socket.h>
#include <netinet/in.h>
#include <unistd.h>
#endif

BankingWebServer::BankingWebServer(int port) : port_(port), running_(false) {}

BankingWebServer::~BankingWebServer() {
    stop();
}

void BankingWebServer::start() {
    running_ = true;
    server_thread_ = std::make_unique<std::thread>([this]() {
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
                std::thread(&BankingWebServer::handle_client, this, client_socket).detach();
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

void BankingWebServer::stop() {
    running_ = false;
    if (server_thread_ && server_thread_->joinable()) {
        server_thread_->join();
    }
}

void BankingWebServer::handle_client(int client_socket) {
    char buffer[4096] = {0};
    recv(client_socket, buffer, 4096, 0);
    std::string response = process_http_request(buffer);
    send(client_socket, response.c_str(), response.size(), 0);
#ifdef _WIN32
    closesocket(client_socket);
#else
    close(client_socket);
#endif
}

std::string BankingWebServer::process_http_request(const std::string& request) {
    // Simple HTTP parsing
    if (request.find("POST /api") != std::string::npos) {
        // Parse POST data, assume JSON-like
        BankRequest req;
        // Parse logic...
        auto bank = Bank::get_instance();
        auto resp = bank->process_request(req);
        std::string json = "{\"status\":\"" + resp.status + "\",\"balance\":" + std::to_string(resp.balance) + ",\"message\":\"" + resp.message + "\"}";
        return "HTTP/1.1 200 OK\r\nContent-Type: application/json\r\n\r\n" + json;
    } else if (request.find("GET /") != std::string::npos) {
        // Serve simple HTML
        std::string html = "<html><body><h1>Banking Web UI</h1><form method='post' action='/api'>...</form></body></html>";
        return "HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n" + html;
    }
    return "HTTP/1.1 404 Not Found\r\n\r\n";
}