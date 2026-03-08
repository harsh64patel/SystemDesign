"""Simple Flask web interface for the banking system.

Run this server and point your browser at http://localhost:5000 to interact with accounts.
"""
from flask import Flask, request, jsonify, render_template
from bank_account import Bank

app = Flask(__name__)
bank = Bank()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api', methods=['POST'])
def api():
    data = request.json
    if not data:
        return jsonify({'status': 'error', 'message': 'Invalid JSON'}), 400
    response = bank.process_request(data)
    return jsonify(response)

if __name__ == '__main__':
    app.run(debug=True)
