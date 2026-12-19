from crypto_lab.blockchain.block import Block


def create_genesis_block() -> Block:
    """Creates the genesis block"""
    index = 0
    data = "Genesis Block CryptoLab"
    previous_hash = "0" * 64
    timestamp = 1700000000.0

    genesis_block = Block(index, data, previous_hash, timestamp)
    return genesis_block
