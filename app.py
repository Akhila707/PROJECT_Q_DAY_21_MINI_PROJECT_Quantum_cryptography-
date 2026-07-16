"""
app.py

Main entry point for the Quantum Security Toolkit.
Displays a simple command-line menu that lets the user run each
module of the toolkit: BB84 Key Distribution, Eve Attack Simulation,
and Eavesdropping Detection.
"""

from bb84 import run_bb84
from attack import run_attack_simulation
from detect import run_detection


def print_menu():
    """Display the main menu options."""
    print("\n====================================")
    print("     Quantum Security Toolkit")
    print("====================================")
    print("1. Run BB84 Protocol")
    print("2. Simulate Eve Attack")
    print("3. Detect Eavesdropping")
    print("4. Exit")
    print("====================================")


def main():
    """Main program loop: show menu, run the chosen module, repeat."""
    while True:
        print_menu()
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            run_bb84(8)
        elif choice == "2":
            run_attack_simulation(8)
        elif choice == "3":
            run_detection(8)
        elif choice == "4":
            print("\nExiting Quantum Security Toolkit. Goodbye!")
            break
        else:
            print("\nInvalid choice. Please enter a number between 1 and 4.")


if __name__ == "__main__":
    main()
