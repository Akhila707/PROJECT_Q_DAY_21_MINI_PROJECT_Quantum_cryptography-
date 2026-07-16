"""
attack.py

Simulates an eavesdropper (Eve) attacking a quantum communication
channel. In real quantum communication, measuring a qubit disturbs
it. We simulate this disturbance by randomly flipping some of the
bits in the transmitted key.
"""

import random

# Probability that Eve's interference flips any given bit.
# 0.30 means roughly 30% of bits will be changed.
ATTACK_PROBABILITY = 0.30


def generate_original_key(n=8):
    """Generate Alice's original secret key (random bits)."""
    return [random.randint(0, 1) for _ in range(n)]


def simulate_eve_attack(original_key, attack_probability=ATTACK_PROBABILITY):
    """Simulate Eve intercepting and disturbing the key.

    For each bit, there is a chance that Eve's measurement flips it
    (0 becomes 1, or 1 becomes 0). Otherwise the bit stays the same.
    """
    modified_key = []
    for bit in original_key:
        if random.random() < attack_probability:
            modified_key.append(1 - bit)  # flip the bit
        else:
            modified_key.append(bit)      # bit unchanged
    return modified_key


def count_errors(original_key, modified_key):
    """Count how many bits differ between the two keys."""
    errors = 0
    for i in range(len(original_key)):
        if original_key[i] != modified_key[i]:
            errors += 1
    return errors


def run_attack_simulation(n=8):
    """Run the full attack simulation and print each step clearly."""
    original_key = generate_original_key(n)
    modified_key = simulate_eve_attack(original_key)
    errors = count_errors(original_key, modified_key)

    print("-" * 40)
    print("Eve Attack Simulation")
    print("-" * 40)
    print("\nOriginal Key:")
    print(original_key)
    print("\nModified Key (after Eve's attack):")
    print(modified_key)
    print("\nErrors:", errors)

    if errors > 0:
        print("\nResult: Attack Detected!")
    else:
        print("\nResult: Communication Secure")
    print("-" * 40)

    return original_key, modified_key, errors


if __name__ == "__main__":
    # Allows this file to be run directly: python attack.py
    run_attack_simulation(8)
