from collections import namedtuple 
Product = namedtuple('Product', ['id', 'name', 'price']) 
p = Product(101, 'Keyboard', 1500) 
print(p.name, p[2]) 
print(p._asdict()) 
updated = p._replace(price=1400) 
print(updated) 
print(p.price) 

Employee = namedtuple('Employee', ['id', 'name', 'department'])
e = Employee(1, "Joe", "R&D")
print(e._asdict())
updated = e._replace(department='Marketing')
print(updated._asdict())