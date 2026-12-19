from crypto_lab.blockchain.blockchain import Blockchain

experiment_blockchain = Blockchain()

experiment_blockchain.add_block("Alexander sends Ivan 10 BTC")
experiment_blockchain.add_block("Ivan sends Alexander 2 BTC")
experiment_blockchain.add_block("Alexander sends Ivan 1 BTC")

print("=== Stage 1: Original blockchain ===")

for block in experiment_blockchain.chain:
    print(block.index, block.data, block.previous_hash, block.hash)

print(f"Chain is valid: {experiment_blockchain.is_valid()}")

print("=== Stage 2: Block data tampering ===")

modified_block = experiment_blockchain.chain[1]
modified_block.data = "Alexander sends Ivan 100 BTC"

print(modified_block.hash, modified_block.calculate_hash())

print(f"Chain is valid: {experiment_blockchain.is_valid()}")

print("=== Stage 3: Recalculating block hash ===")

modified_block.hash = modified_block.calculate_hash()

print(modified_block.hash, experiment_blockchain.chain[2].previous_hash)

print(f"Chain is valid: {experiment_blockchain.is_valid()}")

print("=== Stage 4: Restoring chain links ===")

length = len(experiment_blockchain.chain)

for i in range(2, length):
    current_block = experiment_blockchain.chain[i]
    previous_block = experiment_blockchain.chain[i - 1]

    current_block.previous_hash = previous_block.hash
    current_block.hash = current_block.calculate_hash()

for block in experiment_blockchain.chain:
    print(block.index, block.data, block.previous_hash, block.hash)

print(f"Chain is valid: {experiment_blockchain.is_valid()}")
