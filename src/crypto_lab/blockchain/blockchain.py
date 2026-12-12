from crypto_lab.blockchain.block import Block
from crypto_lab.blockchain.genesis import create_genesis_block


class Blockchain:
    """Represents and manages a chain of blocks."""

    def __init__(self) -> None:
        self.chain: list[Block] = [create_genesis_block()]
