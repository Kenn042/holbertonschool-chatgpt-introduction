#!/usr/bin/python3
import math

class Checkbook:
    def __init__(self):
        self.balance = 0.0

    def deposit(self, amount):
        self.balance += amount
        print("Deposited ${:.2f}".format(amount))
        print("Current Balance: ${:.2f}".format(self.balance))

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds to complete the withdrawal.")
        else:
            self.balance -= amount
            print("Withdrew ${:.2f}".format(amount))
            print("Current Balance: ${:.2f}".format(self.balance))

    def get_balance(self):
        print("Current Balance: ${:.2f}".format(self.balance))

def read_amount(prompt):
    """Ask for an amount until the user enters a valid positive number."""
    while True:
        try:
            amount = float(input(prompt))
        except ValueError:
            print("Invalid amount. Please enter a number.")
            continue
        if not math.isfinite(amount) or amount <= 0:
            print("Invalid amount. Please enter a number greater than 0.")
            continue
        return amount

def main():
    cb = Checkbook()
    while True:
        action = input("What would you like to do? (deposit, withdraw, balance, exit): ").strip().lower()
        if action == 'exit':
            break
        elif action == 'deposit':
            cb.deposit(read_amount("Enter the amount to deposit: $"))
        elif action == 'withdraw':
            cb.withdraw(read_amount("Enter the amount to withdraw: $"))
        elif action == 'balance':
            cb.get_balance()
        else:
            print("Invalid command. Please try again.")

if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye!")
