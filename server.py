# server.py - Server component
import json
import logging
import socket
import threading
from contextlib import suppress
from typing import Optional

from bank import Bank
from bank_types import BankRequest, BankResponse, error_response

LOGGER = logging.getLogger(__name__)


class BankingServer:
    def __init__(self, host: str = "localhost", port: int = 12346, bank: Optional[Bank] = None):
        self.host = host
        self.port = port
        self.bank = bank or Bank()
        self.server_socket: Optional[socket.socket] = None
        self._running = threading.Event()
        self._client_threads: list[threading.Thread] = []

    def start(self) -> None:
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.server_socket.bind((self.host, self.port))
        self.server_socket.listen(5)
        self.server_socket.settimeout(1.0)
        self._running.set()
        LOGGER.info("Server started on %s:%s", self.host, self.port)

        try:
            while self._running.is_set():
                try:
                    client_socket, addr = self.server_socket.accept()
                except socket.timeout:
                    continue
                LOGGER.info("Accepted connection from %s", addr)
                client_thread = threading.Thread(
                    target=self.handle_client,
                    args=(client_socket,),
                    daemon=True,
                )
                self._client_threads.append(client_thread)
                client_thread.start()
        finally:
            self.stop()

    def stop(self) -> None:
        self._running.clear()
        if self.server_socket:
            with suppress(OSError):
                self.server_socket.close()
            self.server_socket = None
        for thread in self._client_threads:
            thread.join(timeout=0.5)

    def handle_client(self, client_socket: socket.socket) -> None:
        with client_socket:
            try:
                while self._running.is_set():
                    data = client_socket.recv(1024)
                    if not data:
                        break
                    response = self._process_data(data)
                    client_socket.sendall(json.dumps(response).encode("utf-8"))
            except OSError as error:
                LOGGER.warning("Socket error while handling client: %s", error)

    def _process_data(self, data: bytes) -> BankResponse:
        try:
            request: BankRequest = json.loads(data.decode("utf-8"))
            return self.bank.process_request(request)
        except json.JSONDecodeError:
            return error_response("Invalid JSON")
        except Exception as error:
            LOGGER.exception("Unexpected server error: %s", error)
            return error_response("Internal server error")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    server = BankingServer()
    server.start()