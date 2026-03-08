import json
import logging
import os
from typing import Dict

from interfaces import AccountStoreInterface

LOGGER = logging.getLogger(__name__)


class JsonAccountStore(AccountStoreInterface):
    """JSON-backed implementation for account balance persistence."""

    def __init__(self, file_path: str = "accounts.json"):
        self.file_path = file_path

    def load(self) -> Dict[str, float]:
        if not os.path.exists(self.file_path):
            return {}
        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                data = json.load(file)
            return {str(account_id): float(balance) for account_id, balance in data.items()}
        except (OSError, ValueError, TypeError) as error:
            LOGGER.warning("Failed to load account data from %s: %s", self.file_path, error)
            return {}

    def save(self, data: Dict[str, float]) -> None:
        temp_path = f"{self.file_path}.tmp"
        with open(temp_path, "w", encoding="utf-8") as file:
            json.dump(data, file)
        os.replace(temp_path, self.file_path)