import hashlib
import json
from time import time


class Block:
    """Represents a separate block in the blockchain."""

    def __init__(self, index: int, data: str, previous_hash: str) -> None:
        self.index = index
        self.data = data
        self.previous_hash = previous_hash
        self.timestamp = time()
        self.hash = self.calculate_hash()

    def calculate_hash(self) -> str:
        """Calculates the hash of the block."""
        dict_dump = {
            "index": self.index,
            "data": self.data,
            "previous_hash": self.previous_hash,
            "timestamp": self.timestamp,
        }
        dump = json.dumps(dict_dump, sort_keys=True)
        dump_bytes = dump.encode("utf-8")
        hash_dump = hashlib.sha256(dump_bytes).hexdigest()
        return hash_dump


# block1 = Block(index=2, data="hello", previous_hash="0")
# print(block1.hash)
# print(block1.calculate_hash())
