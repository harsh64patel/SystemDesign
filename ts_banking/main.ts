import { Bank } from './implementations/Bank';
import { BankingServer } from './implementations/Server';
import { BankingWebServer } from './implementations/WebServer';
import { BankingClient } from './implementations/Client';

async function main() {
    // Start servers
    const server = new BankingServer(12345);
    server.start();

    const webServer = new BankingWebServer(8080);
    webServer.start();

    // Client example
    const client = new BankingClient();
    console.log(await client.deposit('123', 100));
    console.log(await client.getBalance('123'));

    // Keep running
    setTimeout(() => {
        server.stop();
        webServer.stop();
    }, 10000);
}

main();