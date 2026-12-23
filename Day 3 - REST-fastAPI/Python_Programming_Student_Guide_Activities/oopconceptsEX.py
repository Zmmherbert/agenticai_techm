from abc import ABC, abstractmethod 
class Payment(ABC): 
    @abstractmethod 
    def pay(self, amount): 
        pass 
 
class Card(Payment): 
    def pay(self, amount): 
        return f'Card: {amount}' 
 
class UPI(Payment): 
    def pay(self, amount): 
        return f'UPI: {amount}' 
 
for method in [Card(), UPI()]: 
    print(method.pay(500)) 

class Cash(Payment):
    def pay(self, amount):
        return f'Cash: {amount}'

class BankAccount:
    def __init__(self, balance, pin):
        self.balance = balance
        self.pin = pin

    def deposit(self, amount):
        self.balance += amount

    def withdrawal(self, amount, pin):
        if pin == self.pin:
            self.balance -= amount
        else:
            return 'Invalid Pin'