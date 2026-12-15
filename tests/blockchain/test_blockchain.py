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


def test_add_block_appends_block_to_chain(
    blockchain: Blockchain,
) -> None:
    blockchain.add_block("First Block")

    assert len(blockchain.chain) == 2
    assert type(blockchain.chain[-1]) is Block
    assert blockchain.chain[-1].data == "First Block"


@pytest.mark.parametrize(
    "data",
    ["Second Block", "", "Привет, CryptoLab!", "  Bitcoin  "],
)
def test_add_block_preserves_data(
    blockchain: Blockchain,
    data: str,
) -> None:
    blockchain.add_block(data)

    assert blockchain.chain[-1].data == data


def test_add_block_assigns_correct_index(
    blockchain: Blockchain,
) -> None:
    last_index = blockchain.chain[-1].index
    blockchain.add_block("First Block")
    new_index = blockchain.chain[-1].index

    assert new_index == last_index + 1


def test_add_block_links_to_previous_block(
    blockchain: Blockchain,
) -> None:
    last_hash = blockchain.chain[-1].hash
    blockchain.add_block("First Block")
    previous_hash = blockchain.chain[-1].previous_hash

    assert previous_hash == last_hash


def test_add_multiple_blocks(
    blockchain: Blockchain,
) -> None:
    blockchain.add_block("First Block")
    blockchain.add_block("Second Block")
    blockchain.add_block("Third Block")

    chain_length = len(blockchain.chain)
    assert chain_length == 4

    for i in range(1, chain_length):
        current_block = blockchain.chain[i]
        previous_block = blockchain.chain[i - 1]

        assert current_block.index == previous_block.index + 1
        assert current_block.previous_hash == previous_block.hash


def test_add_block_preserves_existing_blocks(
    blockchain: Blockchain,
) -> None:
    blockchain.add_block("First Block")
    chain_length = len(blockchain.chain)
    saved_blocks = []

    for i in range(chain_length):
        block = blockchain.chain[i]

        saved_blocks.append(
            (
                block.index,
                block.data,
                block.previous_hash,
                block.timestamp,
                block.hash,
            )
        )

    blockchain.add_block("Second Block")

    for i in range(chain_length):
        block = blockchain.chain[i]

        assert saved_blocks[i] == (
            block.index,
            block.data,
            block.previous_hash,
            block.timestamp,
            block.hash,
        )


def test_add_block_does_not_affect_other_blockchains(
    blockchain: Blockchain,
) -> None:
    other_blockchain = Blockchain()

    old_length = len(blockchain.chain)
    other_old_length = len(other_blockchain.chain)

    blockchain.add_block("First Block")

    assert len(blockchain.chain) == old_length + 1
    assert len(other_blockchain.chain) == other_old_length
