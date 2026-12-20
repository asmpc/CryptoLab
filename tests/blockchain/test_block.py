from time import time

import pytest

from crypto_lab.blockchain.block import Block


@pytest.fixture
def block() -> Block:

    index = 7
    data = "89"
    previous_hash = "63a482b50e456478d254f471c78d0e1747801405bdfedb31c15c677ff591eace"

    block = Block(index, data, previous_hash)

    return block


def test_block_creation(block) -> None:

    index = 7
    data = "89"
    previous_hash = "63a482b50e456478d254f471c78d0e1747801405bdfedb31c15c677ff591eace"
    nonce = 0

    assert block.index == index
    assert block.data == data
    assert block.previous_hash == previous_hash
    assert block.nonce == nonce


def test_block_hash_format(block: Block) -> None:

    assert isinstance(block, Block)
    assert isinstance(block.hash, str)
    assert len(block.hash) == 64


def test_block_hash_consistency(block: Block) -> None:

    hash_calc = block.calculate_hash()

    assert block.hash == hash_calc


def test_block_hash_determinism(block: Block) -> None:

    hash_calc_1 = block.calculate_hash()
    hash_calc_2 = block.calculate_hash()

    assert hash_calc_1 == hash_calc_2


@pytest.mark.parametrize(
    "attribute, new_value",
    [
        ("index", 8),
        ("timestamp", 1700000000.0),
        ("data", "99"),
        ("previous_hash", "0" * 64),
        ("nonce", 7),
    ],
)
def test_block_hash_changes_when_attribute_changes(
    block: Block,
    attribute: str,
    new_value: str | int | float,
) -> None:
    hash_first = block.hash
    setattr(block, attribute, new_value)
    hash_second = block.calculate_hash()
    assert hash_first != hash_second


def test_calculate_hash_does_not_modify_stored_hash(block: Block) -> None:
    original_hash = block.hash

    block.data = "99"

    new_hash = block.calculate_hash()

    assert new_hash != block.hash
    assert block.hash == original_hash


def test_block_hash_serialization_unambiguity() -> None:

    index_1 = 1
    index_2 = 12
    data_1 = "23"
    data_2 = "3"
    previous_hash = "0" * 64

    block_1 = Block(index_1, data_1, previous_hash)
    block_2 = Block(index_2, data_2, previous_hash)

    block_2.timestamp = block_1.timestamp

    assert block_1.calculate_hash() != block_2.calculate_hash()


def test_block_timestamp_defaults_to_current_time() -> None:

    before = time()

    block = Block(3, "333", "0" * 64)

    after = time()

    assert before <= block.timestamp <= after


@pytest.mark.parametrize(
    "timestamp",
    [1700000000.0, 0.0],
)
def test_block_uses_provided_timestamp(timestamp: float) -> None:

    block = Block(3, "333", "0" * 64, timestamp)

    assert block.timestamp == timestamp


def test_block_uses_provided_nonce() -> None:
    index = 7
    data = "89"
    previous_hash = "63a482b50e456478d254f471c78d0e1747801405bdfedb31c15c677ff591eace"
    nonce = 3

    block = Block(index, data, previous_hash, nonce=nonce)

    assert block.nonce == nonce
