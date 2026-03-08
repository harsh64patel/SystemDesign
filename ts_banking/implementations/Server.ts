import * as net from 'net';
import { Bank } from './Bank';
import { BankRequest } from '../interfaces/BankInterface';

export class BankingServer {
    private port: number;
    private server?: net.Server;

    constructor(port: number = 12345) {
        this.port = port;
    }

    start(): void {
        this.server = net.createServer((socket) => {
            socket.on('data', (data) => {
                const message = data.toString().trim();
                const response = this.processMessage(message);
                socket.write(response + '\n');
                socket.end();
            });
        });

        this.server.listen(this.port, () => {
            console.log(`Banking server listening on port ${this.port}`);
        });
    }

    stop(): void {
        this.server?.close();
    }

    private processMessage(message: string): string {
        // Simple parsing, e.g., "deposit 123 100"
        const parts = message.split(' ');
        const request: BankRequest = {
            action: parts[0],
            account_id: parts[1],
            amount: parts[2] ? parseFloat(parts[2]) : undefined
        };
        const bank = Bank.getInstance();
        const resp = bank.processRequest(request);
        return `Status: ${resp.status}, Balance: ${resp.balance}, Message: ${resp.message}`;
    }
}