class Product: 
    def __init__(self, name, price, qty): 
        self.name = name 
        self.price = price 
        self.qty = qty 
 
    def stock_value(self): 
        return self.price * self.qty 
 
p1 = Product('Mouse', 500, 10) 
p2 = Product('Keyboard', 1500, 3) 
print(p1.name, p1.stock_value()) 
print(p2.name, p2.stock_value()) 

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average(self):
        return sum(self.marks) / len(self.marks)

s1 = Student("Joe", [75, 78, 85])
print(s1.average())