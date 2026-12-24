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
    assert blockchain.difficulty == 2


def test_blockchain_contains_genesis_block(blockchain: Blockchain) -> None:
    genesis_block = blockchain.chain[0]

    assert isinstance(genesis_block, Block)
    assert genesis_block.index == 0
    assert genesis_block.data == "Genesis Block CryptoLab"
    assert genesis_block.previous_hash == "0" * 64
    assert genesis_block.timestamp == 1700000000.0
    assert genesis_block.nonce == 0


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


def test_is_valid_accepts_genesis_only_chain(
    blockchain: Blockchain,
) -> None:

    assert blockchain.is_valid() is True


def test_is_valid_accepts_chain_with_multiple_blocks(
    blockchain: Blockchain,
) -> None:

    blockchain.add_block("First Block")
    blockchain.add_block("Second Block")
    blockchain.add_block("Third Block")

    assert blockchain.is_valid() is True


def test_is_valid_rejects_empty_chain(
    blockchain: Blockchain,
) -> None:

    blockchain.chain.clear()

    assert blockchain.is_valid() is False


@pytest.mark.parametrize(
    "attribute, new_value",
    [
        ("index", 1),
        ("data", "Modified Genesis"),
        ("previous_hash", "1" * 64),
        ("timestamp", 1800000000.0),
        ("hash", "0" * 64),
        ("nonce", 7),
    ],
)
def test_is_valid_rejects_modified_genesis_block(
    blockchain: Blockchain,
    attribute: str,
    new_value: str | int | float,
) -> None:

    setattr(blockchain.chain[0], attribute, new_value)

    assert blockchain.is_valid() is False


def test_is_valid_rejects_invalid_block_index(
    blockchain: Blockchain,
) -> None:

    blockchain.add_block("First Block")
    blockchain.add_block("Second Block")
    blockchain.add_block("Third Block")

    block = blockchain.chain[-1]
    block.index = 7
    block.mine(blockchain.difficulty)

    assert block.has_valid_pow(blockchain.difficulty) is True
    assert blockchain.is_valid() is False


def test_is_valid_rejects_modified_block_data(
    blockchain: Blockchain,
) -> None:

    blockchain.add_block("First Block")
    blockchain.add_block("Second Block")
    blockchain.add_block("Third Block")

    block = blockchain.chain[-1]
    block.data = "Modified Data"

    assert blockchain.is_valid() is False


def test_is_valid_rejects_broken_hash_link(
    blockchain: Blockchain,
) -> None:

    blockchain.add_block("First Block")
    blockchain.add_block("Second Block")
    blockchain.add_block("Third Block")

    block = blockchain.chain[-2]
    block.data = "Modified Data"
    block.mine(blockchain.difficulty)

    assert block.has_valid_pow(blockchain.difficulty) is True
    assert block.hash != blockchain.chain[-1].previous_hash
    assert blockchain.is_valid() is False


def test_is_valid_does_not_modify_chain(
    blockchain: Blockchain,
) -> None:

    blockchain.add_block("First Block")
    blockchain.add_block("Second Block")
    blockchain.add_block("Third Block")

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
                block.nonce,
            )
        )

    blockchain.is_valid()

    assert len(blockchain.chain) == chain_length

    for i in range(chain_length):
        block = blockchain.chain[i]

        assert saved_blocks[i] == (
            block.index,
            block.data,
            block.previous_hash,
            block.timestamp,
            block.hash,
            block.nonce,
        )


@pytest.mark.parametrize(
    "difficulty",
    [0, 1, 2, 3, 4],
)
def test_blockchain_accepts_valid_difficulty(difficulty: int) -> None:
    blockchain = Blockchain(difficulty=difficulty)

    assert blockchain.difficulty == difficulty


@pytest.mark.parametrize(
    "difficulty",
    ["2", 2.0, True, False, None],
)
def test_blockchain_rejects_invalid_difficulty_type(difficulty: object) -> None:
    with pytest.raises(TypeError, match="Difficulty must be an integer."):
        Blockchain(difficulty=difficulty)


@pytest.mark.parametrize(
    "difficulty",
    [-1, 5],
)
def test_blockchain_rejects_out_of_range_difficulty(difficulty: int) -> None:
    with pytest.raises(ValueError, match="Difficulty must be between 0 and 4."):
        Blockchain(difficulty=difficulty)


@pytest.mark.parametrize(
    "difficulty",
    [0, 1, 2, 3],
)
def test_add_block_mines_block_with_chain_difficulty(difficulty: int) -> None:
    blockchain = Blockchain(difficulty=difficulty)
    blockchain.add_block("First Block")
    assert blockchain.chain[-1].hash.startswith("0" * difficulty) is True
    assert blockchain.chain[-1].hash == blockchain.chain[-1].calculate_hash()


def test_is_valid_rejects_insufficient_pow() -> None:
    difficulty = 2
    blockchain = Blockchain(difficulty)
    start_block = blockchain.chain[-1]

    index = start_block.index + 1
    data = "First Block"
    previous_hash = start_block.hash
    timestamp = 1700000000.0
    block_1 = Block(index, data, previous_hash, timestamp)

    blockchain.chain.append(block_1)
    last_block = blockchain.chain[-1]

    assert last_block.hash == last_block.calculate_hash()
    assert last_block.hash.startswith("0" * difficulty) is False
    assert blockchain.is_valid() is False


@pytest.mark.parametrize("difficulty", [0, 1, 2, 3, 4])
def test_is_valid_accepts_genesis_only_chain_at_any_difficulty(difficulty: int) -> None:
    blockchain = Blockchain(difficulty)

    assert len(blockchain.chain) == 1
    assert blockchain.difficulty == difficulty
    assert blockchain.is_valid() is True
