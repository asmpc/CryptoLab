import hashlib
import json
from time import time

from crypto_lab.blockchain.difficulty import validate_difficulty


class Block:
    """Represents a separate block in the blockchain."""

    def __init__(
        self,
        index: int,
        data: str,
        previous_hash: str,
        timestamp: float | None = None,
        nonce: int = 0,
    ) -> None:
        self.index = index
        self.data = data
        self.previous_hash = previous_hash
        self.timestamp = time() if timestamp is None else timestamp
        self.nonce = nonce
        self.hash = self.calculate_hash()

    def calculate_hash(self) -> str:
        """Calculates the hash of the block."""
        dict_dump = {
            "index": self.index,
            "data": self.data,
            "previous_hash": self.previous_hash,
            "timestamp": self.timestamp,
            "nonce": self.nonce,
        }
        dump = json.dumps(dict_dump, sort_keys=True)
        dump_bytes = dump.encode("utf-8")
        hash_dump = hashlib.sha256(dump_bytes).hexdigest()
        return hash_dump

    def mine(self, difficulty: int) -> None:
        validate_difficulty(difficulty)

        mine_hash = self.calculate_hash()

        while not mine_hash.startswith("0" * difficulty):
            self.nonce += 1
            mine_hash = self.calculate_hash()

        self.hash = mine_hash

    def has_valid_pow(self, difficulty: int) -> bool:
        validate_difficulty(difficulty)
        current_hash = self.calculate_hash()
        return self.hash == current_hash and current_hash.startswith("0" * difficulty)
