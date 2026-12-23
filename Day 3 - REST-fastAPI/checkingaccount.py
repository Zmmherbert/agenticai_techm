from account import Account

class CheckingAccount(Account):
    def __init__(self, number=0, name="", balance=0, is_active=False, overdraft_enabled = False):
        super().__init__(number, name, balance, is_active)
        self.overdraft_enabled = overdraft_enabled

    def toggle_overdraft_facility(self):
        self.overdraft_enabled = not self.overdraft_enabled

    def withdraw(self, amount):
        if self.is_active and (amount <= self.balance or self.overdraft_enabled) and amount >= 0:
            self.balance -= amount
            return True
        return False

checking1 = CheckingAccount(1, "Zander Herbert", 100.0, True)

# print(checking1.overdraft_enabled)
# checking1.withdraw(101)
# print(checking1.balance)
# checking1.toggle_overdraft_facility()
# print(checking1.overdraft_enabled)
# checking1.withdraw(101)
# print(checking1.balance)
# checking1.toggle_overdraft_facility()
# print(checking1.overdraft_enabled)