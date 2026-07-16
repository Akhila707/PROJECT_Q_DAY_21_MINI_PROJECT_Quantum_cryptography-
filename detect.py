"""
detect.py

Detects eavesdropping by comparing Alice's and Bob's keys and
calculating the error rate. If the error rate is above an acceptable
threshold, we conclude that someone (Eve) intercepted the
communication.
"""

import random

# If the error rate is above this percentage, we flag an eavesdropper.
ERROR_THRESHOLD_PERCENT = 10


def generate_sample_keys(n=8):
    """Generate a sample Alice key and a Bob key for demonstration.

    Bob's key starts as a copy of Alice's key, then a few bits are
    randomly flipped to simulate channel noise or an eavesdropper.
    """
    alice_key = [random.randint(0, 1) for _ in range(n)]
    bob_key = alice_key.copy()

    # Randomly flip about 25% of Bob's bits to simulate interference
    for i in range(len(bob_key)):
        if random.random() < 0.25:
            bob_key[i] = 1 - bob_key[i]

    return alice_key, bob_key


def compare_keys(alice_key, bob_key):
    """Count how many bits differ between Alice's and Bob's keys."""
    errors = 0
    for i in range(len(alice_key)):
        if alice_key[i] != bob_key[i]:
            errors += 1
    return errors


def calculate_error_rate(errors, total_bits):
    """Calculate the percentage of bits that do not match."""
    return (errors / total_bits) * 100


def run_detection(n=8):
    """Run the full eavesdropping detection process and print results."""
    alice_key, bob_key = generate_sample_keys(n)
    errors = compare_keys(alice_key, bob_key)
    error_rate = calculate_error_rate(errors, len(alice_key))

    print("-" * 40)
    print("Eavesdropping Detection")
    print("-" * 40)
    print("\nAlice Key:")
    print(alice_key)
    print("\nBob Key:")
    print(bob_key)
    print("\nErrors:", errors)
    print("Error Rate: {:.1f}%".format(error_rate))

    print()
    if error_rate > ERROR_THRESHOLD_PERCENT:
        print("Warning: Eavesdropper Detected!")
    else:
        print("Secure Communication")
    print("-" * 40)

    return alice_key, bob_key, errors, error_rate


if __name__ == "__main__":
    # Allows this file to be run directly: python detect.py
    run_detection(8)
