from crypto_lab.blockchain.block import Block
from crypto_lab.blockchain.difficulty import validate_difficulty
from crypto_lab.blockchain.genesis import create_genesis_block


class Blockchain:
    """Represents and manages a chain of blocks."""

    def __init__(self, difficulty: int = 2) -> None:
        validate_difficulty(difficulty)
        self.difficulty = difficulty
        self.chain: list[Block] = [create_genesis_block()]

    def add_block(self, data: str) -> None:
        """Creates and appends a new block to the chain."""
        last_block = self.chain[-1]
        index = last_block.index + 1
        previous_hash = last_block.hash
        new_block = Block(index, data, previous_hash)
        new_block.mine(self.difficulty)
        self.chain.append(new_block)

    def is_valid(self) -> bool:
        """Checks if the chain is valid."""
        if not self.chain:
            return False

        first_block = self.chain[0]
        reference_block = create_genesis_block()

        if (
            first_block.index != reference_block.index
            or first_block.previous_hash != reference_block.previous_hash
            or first_block.timestamp != reference_block.timestamp
            or first_block.hash != reference_block.hash
            or first_block.data != reference_block.data
            or first_block.nonce != reference_block.nonce
        ):
            return False

        length = len(self.chain)

        for i in range(1, length):
            current_block = self.chain[i]
            previous_block = self.chain[i - 1]
            if (
                current_block.previous_hash != previous_block.hash
                or current_block.index != previous_block.index + 1
                or not current_block.has_valid_pow(self.difficulty)
            ):
                return False

        return True
