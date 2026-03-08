import * as http from 'http';
import { Bank } from './Bank';
import { BankRequest } from '../interfaces/BankInterface';

export class BankingWebServer {
    private port: number;
    private server?: http.Server;

    constructor(port: number = 8080) {
        this.port = port;
    }

    start(): void {
        this.server = http.createServer((req, res) => {
            if (req.method === 'POST' && req.url === '/api') {
                let body = '';
                req.on('data', chunk => body += chunk);
                req.on('end', () => {
                    const request: BankRequest = JSON.parse(body);
                    const bank = Bank.getInstance();
                    const response = bank.processRequest(request);
                    res.writeHead(200, { 'Content-Type': 'application/json' });
                    res.end(JSON.stringify(response));
                });
            } else if (req.method === 'GET' && req.url === '/') {
                res.writeHead(200, { 'Content-Type': 'text/html' });
                res.end(`
                    <html>
                    <body>
                        <h1>Banking Web UI</h1>
                        <form method="post" action="/api">
                            <input name="action" placeholder="action" required>
                            <input name="account_id" placeholder="account_id" required>
                            <input name="amount" placeholder="amount">
                            <button type="submit">Send</button>
                        </form>
                    </body>
                    </html>
                `);
            } else {
                res.writeHead(404);
                res.end();
            }
        });

        this.server.listen(this.port, () => {
            console.log(`Web server listening on port ${this.port}`);
        });
    }

    stop(): void {
        this.server?.close();
    }
}