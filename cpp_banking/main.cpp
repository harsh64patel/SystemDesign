#include "implementations/Bank.h"
#include "implementations/Server.h"
#include "implementations/Client.h"
#include "implementations/WebServer.h"
#include <iostream>
#include <thread>

int main() {
    // Example usage
    auto bank = Bank::get_instance();

    // Start servers
    BankingServer server(12345);
    server.start();

    BankingWebServer web_server(8080);
    web_server.start();

    // Client example
    BankingClient client;
    std::cout << client.deposit("123", 100) << std::endl;
    std::cout << client.get_balance("123") << std::endl;

    // Wait
    std::this_thread::sleep_for(std::chrono::seconds(10));

    server.stop();
    web_server.stop();

    return 0;
}