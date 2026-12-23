from account import Account

class SavingsAccount(Account):
    def __init__(self, number=0, name="", balance=0, is_active=False, interest_rate=0.01):
        super().__init__(number, name, balance, is_active)
        self.interest_rate = interest_rate

    def apply_interest(self):
        interest = self.balance * self.interest_rate
        self.balance += interest
        return interest