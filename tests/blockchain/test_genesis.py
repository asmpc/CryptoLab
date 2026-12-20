from crypto_lab.blockchain.block import Block
from crypto_lab.blockchain.genesis import create_genesis_block


def test_genesis_block_creation() -> None:

    block = create_genesis_block()

    assert isinstance(block, Block)
    assert block.index == 0
    assert block.data == "Genesis Block CryptoLab"
    assert block.previous_hash == "0" * 64
    assert block.timestamp == 1700000000.0
    assert block.nonce == 0


def test_genesis_block_hash_consistency() -> None:

    block = create_genesis_block()
    saved_hash = block.hash
    calculated_hash = block.calculate_hash()

    assert calculated_hash == saved_hash


def test_genesis_block_is_reproducible() -> None:

    block_1 = create_genesis_block()
    block_2 = create_genesis_block()

    assert block_1.hash == block_2.hash
    assert block_1.index == block_2.index
    assert block_1.data == block_2.data
    assert block_1.previous_hash == block_2.previous_hash
    assert block_1.timestamp == block_2.timestamp
    assert block_1.nonce == block_2.nonce


def test_genesis_block_instances_are_independent() -> None:

    block_1 = create_genesis_block()
    block_2 = create_genesis_block()

    assert block_1 is not block_2
