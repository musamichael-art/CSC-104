class Account:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited: ${amount}")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdrawn: ${amount}")
        else:
            print("Insufficient balance")

    def display_balance(self):
        print(f"Current Balance: ${self.balance}")


class SavingsAccount(Account):

    # Adding withdrawal limit attribute
    withdraw_limit = 100

    def __init__(self, balance):
        super().__init__(balance)

    # Overriding withdrawal behavior
    def withdraw(self, amount):

        if amount > self.withdraw_limit:
            print(f"Withdrawal failed! Limit is ${self.withdraw_limit}")

        elif amount > self.balance:
            print("Insufficient balance")

        else:
            self.balance -= amount
            print(f"Withdrawn: ${amount}")


# Testing the program
account = SavingsAccount(500)

account.display_balance()

account.withdraw(50)     # Allowed
account.display_balance()

account.withdraw(150)    # Exceeds limit
account.display_balance()