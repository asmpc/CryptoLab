from crypto_lab.blockchain.block import Block
from crypto_lab.blockchain.genesis import create_genesis_block


class Blockchain:
    """Represents and manages a chain of blocks."""

    def __init__(self) -> None:
        self.chain: list[Block] = [create_genesis_block()]

    def add_block(self, data: str) -> None:
        """Creates and appends a new block to the chain."""
        last_block = self.chain[-1]
        index = last_block.index + 1
        previous_hash = last_block.hash
        new_block = Block(index, data, previous_hash)
        self.chain.append(new_block)
