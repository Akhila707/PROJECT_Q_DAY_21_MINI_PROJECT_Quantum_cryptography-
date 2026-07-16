"""
bb84.py

Implementation of the BB84 Quantum Key Distribution (QKD) protocol.

BB84 lets two people (Alice and Bob) create a shared secret key.
Alice picks random bits and random "bases" to encode them.
Bob picks his own random bases to measure the incoming bits.
Whenever Alice and Bob happen to use the SAME basis, that bit
becomes part of the final shared secret key.
"""

import random


def generate_bits(n):
    """Generate a list of n random binary bits (0 or 1)."""
    return [random.randint(0, 1) for _ in range(n)]


def generate_bases(n):
    """Generate a list of n random bases.

    '+' = Rectilinear basis (Horizontal / Vertical)
    'x' = Diagonal basis (45 degrees / 135 degrees)
    """
    return [random.choice(['+', 'x']) for _ in range(n)]


def generate_shared_key(alice_bits, alice_bases, bob_bases):
    """Compare Alice's and Bob's bases.

    Whenever the bases match, Bob would have measured the correct
    bit, so that bit is kept as part of the shared secret key.
    """
    shared_key = []
    for i in range(len(alice_bits)):
        if alice_bases[i] == bob_bases[i]:
            shared_key.append(alice_bits[i])
    return shared_key


def run_bb84(n=8):
    """Run the full BB84 protocol and print each step clearly."""
    # Step 1: Alice generates random bits and random bases
    alice_bits = generate_bits(n)
    alice_bases = generate_bases(n)

    # Step 2: Bob independently chooses his own random bases
    bob_bases = generate_bases(n)

    # Step 3: Alice and Bob compare bases (publicly) and build the key
    shared_key = generate_shared_key(alice_bits, alice_bases, bob_bases)

    # Display results in a clean, readable format
    print("-" * 40)
    print("BB84 Quantum Key Distribution")
    print("-" * 40)
    print("\nAlice Bits:")
    print(alice_bits)
    print("\nAlice Bases:")
    print(alice_bases)
    print("\nBob Bases:")
    print(bob_bases)
    print("\nShared Secret Key:")
    print(shared_key)
    print("-" * 40)

    return alice_bits, alice_bases, bob_bases, shared_key


if __name__ == "__main__":
    # Allows this file to be run directly: python bb84.py
    run_bb84(8)
