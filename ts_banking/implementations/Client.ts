import * as net from 'net';

export class BankingClient {
    private host: string;
    private port: number;

    constructor(host: string = '127.0.0.1', port: number = 12345) {
        this.host = host;
        this.port = port;
    }

    sendRequest(message: string): Promise<string> {
        return new Promise((resolve, reject) => {
            const client = net.createConnection({ host: this.host, port: this.port }, () => {
                client.write(message);
            });

            client.on('data', (data) => {
                resolve(data.toString());
                client.end();
            });

            client.on('error', reject);
        });
    }

    deposit(accountId: string, amount: number): Promise<string> {
        return this.sendRequest(`deposit ${accountId} ${amount}`);
    }

    withdraw(accountId: string, amount: number): Promise<string> {
        return this.sendRequest(`withdraw ${accountId} ${amount}`);
    }

    getBalance(accountId: string): Promise<string> {
        return this.sendRequest(`balance ${accountId}`);
    }
}