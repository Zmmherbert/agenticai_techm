# Class to define a bank account
class Account:
    def __init__(self, number=0, name="", balance=0.0, is_active=False):
        self.number = number
        self.name = name
        self.balance = balance
        self.is_active = is_active

    # Withdraws amount from balance if the account is active and the money is there
    # Returns true on success
    def withdraw(self, amount):
        if self.is_active and amount <= self.balance and amount >= 0:
            self.balance -= amount
            return True
        return False

    # Deposits amount to balance if account is active
    # Returns true on success
    def deposit(self, amount):
        if self.is_active and amount >= 0:
            self.balance += amount
            return True
        return False

    # ---------------------------- Geters and Setters ---------------------------- #
    def get_balance(self):
        return self.balance

account1 = Account(1, "Zander Herbert", 0.0, True)
account2 = Account(2, "John Doe", 100.0, True)

# print(account2.get_balance())
# account2.withdraw(50)
# print(account2.get_balance())
# account2.deposit(250)
# print(account2.get_balance())
