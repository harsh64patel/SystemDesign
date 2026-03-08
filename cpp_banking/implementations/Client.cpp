#include "Client.h"
#include <iostream>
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

BankingClient::BankingClient(const std::string& host, int port) : host_(host), port_(port) {}

std::string BankingClient::send_request(const std::string& message) {
#ifdef _WIN32
    WSADATA wsaData;
    WSAStartup(MAKEWORD(2, 2), &wsaData);
#endif

    int sock = socket(AF_INET, SOCK_STREAM, 0);
    sockaddr_in serv_addr;
    serv_addr.sin_family = AF_INET;
    serv_addr.sin_port = htons(port_);
    inet_pton(AF_INET, host_.c_str(), &serv_addr.sin_addr);

    connect(sock, (struct sockaddr*)&serv_addr, sizeof(serv_addr));
    send(sock, message.c_str(), message.size(), 0);

    char buffer[1024] = {0};
    recv(sock, buffer, 1024, 0);
    std::string response(buffer);

#ifdef _WIN32
    closesocket(sock);
    WSACleanup();
#else
    close(sock);
#endif

    return response;
}

std::string BankingClient::deposit(const std::string& account_id, double amount) {
    return send_request("deposit " + account_id + " " + std::to_string(amount));
}

std::string BankingClient::withdraw(const std::string& account_id, double amount) {
    return send_request("withdraw " + account_id + " " + std::to_string(amount));
}

std::string BankingClient::get_balance(const std::string& account_id) {
    return send_request("balance " + account_id);
}