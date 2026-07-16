# Quantum Security Toolkit

## Project Overview

The **Quantum Security Toolkit** is a beginner-friendly Python project that
demonstrates the core ideas behind **Quantum Key Distribution (QKD)** using
the famous **BB84 protocol**, introduced in 1984 by Charles Bennett and
Gilles Brassard.

The toolkit simulates:

- Two users (Alice and Bob) generating a shared secret key using the BB84
  protocol.
- An eavesdropper (Eve) attempting to intercept the communication.
- Detection of eavesdropping by comparing keys and calculating an error
  rate.

## Objectives

- Understand the basics of quantum cryptography.
- Learn how a secret key is generated using random bits and random bases.
- Simulate an attacker (Eve) trying to intercept quantum communication.
- Detect eavesdropping using measurement errors.
- Observe how quantum mechanics can protect communication without relying
  on complex mathematical encryption.

## Installation

### 1. Create a Virtual Environment

```
python -m venv venv
```

Activate it:

**Windows**
```
venv\Scripts\activate
```

**Linux / macOS**
```
source venv/bin/activate
```

### 2. Install Dependencies

```
pip install -r requirements.txt
```

## How to Run

Run the main program from the project folder:

```
python app.py
```

You will see a menu like this:

```
====================================
     Quantum Security Toolkit
====================================
1. Run BB84 Protocol
2. Simulate Eve Attack
3. Detect Eavesdropping
4. Exit
====================================
```

Choose an option by entering a number from 1 to 4.

Each module can also be run directly on its own:

```
python bb84.py
python attack.py
python detect.py
```

## Expected Output

Running the BB84 protocol produces output similar to:

```
----------------------------------
BB84 Quantum Key Distribution
----------------------------------

Alice Bits:
[1, 0, 1, 0, 1, 1, 0, 0]

Alice Bases:
['+', 'x', '+', 'x', '+', '+', 'x', '+']

Bob Bases:
['+', '+', '+', 'x', 'x', '+', '+', '+']

Shared Secret Key:
[1, 1, 1, 0]
----------------------------------
```

Running the attack simulation produces output similar to:

```
----------------------------------
Eve Attack Simulation
----------------------------------

Original Key:
[1, 0, 1, 1, 0, 0, 1, 0]

Modified Key (after Eve's attack):
[1, 1, 1, 1, 0, 1, 1, 0]

Errors: 2

Result: Attack Detected!
----------------------------------
```

Running the eavesdropping detection produces output similar to:

```
----------------------------------
Eavesdropping Detection
----------------------------------

Alice Key:
[1, 0, 1, 1, 0, 1, 0, 1]

Bob Key:
[1, 0, 0, 1, 0, 1, 1, 1]

Errors: 2
Error Rate: 25.0%

Warning: Eavesdropper Detected!
----------------------------------
```

Since the project uses random numbers, the exact values will differ every
time you run it.

## Folder Structure

```
QuantumSecurityToolkit/
│
├── app.py              # Main menu program
├── bb84.py              # BB84 Protocol implementation
├── attack.py             # Simulates Eve's attack
├── detect.py             # Detects eavesdropping
├── requirements.txt         # Package list
├── README.md             # Project documentation
└── .gitignore            # Files ignored by Git
```

## Technologies Used

- Python 3.11
- Qiskit
- NumPy
- Matplotlib

## Future Improvements

- IBM Quantum Cloud Integration
- Graphical User Interface (GUI)
- Real-time Quantum Circuit Visualization
- Secure Chat Application
- Multi-user Quantum Communication
- Quantum Network Simulation
- Quantum Random Number Generator (QRNG)
- AES + Quantum Hybrid Encryption
- Cloud-based Quantum Key Distribution
- Performance Dashboard

## Screenshots

- Screenshot: BB84 Protocol Output
- Screenshot: Attack Simulation Output
- Screenshot: Eavesdropping Detection Output
