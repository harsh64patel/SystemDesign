"""Simple Flask web interface for the banking system.

Run this server and point your browser at http://localhost:5000 to interact with accounts.
"""
from flask import Flask, request, jsonify
from bank import Bank
from bank_types import BankRequest, BankResponse

app = Flask(__name__)
bank = Bank()

@app.route('/')
def index():
    return '''
    <!doctype html>
    <html lang="en">
    <head>
      <meta charset="utf-8">
      <title>Banking Web UI</title>
    </head>
    <body>
      <h1>Banking System</h1>
      <form id="form">
        <label for="action">Action:</label>
        <select id="action" name="action">
          <option value="deposit">Deposit</option>
          <option value="withdraw">Withdraw</option>
          <option value="balance">Balance</option>
        </select><br/>
        <label for="account_id">Account ID:</label>
        <input type="text" id="account_id" name="account_id" required><br/>
        <label for="amount">Amount:</label>
        <input type="number" id="amount" name="amount"><br/>
        <button type="submit">Send</button>
      </form>
      <button id="undo-btn">Undo Last Action</button>
      <button id="redo-btn">Redo Last Action</button>
      <pre id="response"></pre>
      <script>
        const form = document.getElementById('form');
        const undoBtn = document.getElementById('undo-btn');
        const redoBtn = document.getElementById('redo-btn');
        const responseEl = document.getElementById('response');
        form.addEventListener('submit', async e => {
          e.preventDefault();
          const action = document.getElementById('action').value;
          const account_id = document.getElementById('account_id').value;
          const amount = parseFloat(document.getElementById('amount').value) || 0;
          const payload = { action, account_id };
          if (action !== 'balance') payload.amount = amount;
          const res = await fetch('/api', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
          });
          const data = await res.json();
          responseEl.textContent = `${data.message || ''}\nBalance: ${data.balance}`;
        });
        undoBtn.addEventListener('click', async () => {
          const res = await fetch('/undo', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' }
          });
          const data = await res.json();
          responseEl.textContent = `${data.message || ''}\nBalance: ${data.balance}`;
        });
        redoBtn.addEventListener('click', async () => {
          const res = await fetch('/redo', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' }
          });
          const data = await res.json();
          responseEl.textContent = `${data.message || ''}\nBalance: ${data.balance}`;
        });
      </script>
    </body>
    </html>
    '''

@app.route('/api', methods=['POST'])
def api() -> BankResponse:
    data = request.json
    if not data:
        return jsonify({'status': 'error', 'balance': None, 'message': 'Invalid JSON'}), 400
    response = bank.process_request(data)
    return jsonify(response)

@app.route('/undo', methods=['POST'])
def undo() -> BankResponse:
    response = bank.undo_last()
    return jsonify(response)

@app.route('/redo', methods=['POST'])
def redo() -> BankResponse:
    response = bank.redo_last()
    return jsonify(response)

if __name__ == '__main__':
    app.run(debug=True)
