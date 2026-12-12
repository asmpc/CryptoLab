import pytest

from crypto_lab.blockchain.block import Block
from crypto_lab.blockchain.blockchain import Blockchain


@pytest.fixture
def blockchain() -> Blockchain:
    blockchain = Blockchain()

    return blockchain


def test_blockchain_initialization(blockchain: Blockchain) -> None:
    assert isinstance(blockchain.chain, list)
    assert len(blockchain.chain) == 1


def test_blockchain_contains_genesis_block(blockchain: Blockchain) -> None:
    genesis_block = blockchain.chain[0]

    assert isinstance(genesis_block, Block)
    assert genesis_block.index == 0
    assert genesis_block.data == "Genesis Block CryptoLab"
    assert genesis_block.previous_hash == "0" * 64
    assert genesis_block.timestamp == 1700000000.0


def test_blockchain_instances_have_independent_chains(blockchain: Blockchain) -> None:
    blockchain_new = Blockchain()

    assert blockchain.chain is not blockchain_new.chain


def test_blockchain_genesis_hash_is_reproducible(
    blockchain: Blockchain,
) -> None:
    genesis_block = blockchain.chain[0]
    blockchain_new = Blockchain()
    genesis_block_new = blockchain_new.chain[0]

    assert genesis_block.hash == genesis_block_new.hash


def test_blockchain_genesis_blocks_are_independent(
    blockchain: Blockchain,
) -> None:
    genesis_block = blockchain.chain[0]
    blockchain_new = Blockchain()
    genesis_block_new = blockchain_new.chain[0]

    assert genesis_block is not genesis_block_new
