square = lambda n: n ** 2 
print(square(5)) 
products = [('Mouse', 500), ('Monitor', 9000), 
            ('Keyboard', 1500)] 
print(sorted(products, key=lambda p: p[1])) 
nums = [1, 2, 3, 4, 5] 
print(list(map(lambda n: n * 2, nums))) 
print(list(filter(lambda n: n % 2 == 0, nums))) 

employee_records = [('Joe', 50000),('Bob', 55000),('Frank', 60000)]
print(sorted(employee_records, key=lambda e: e[1]))
print(list(filter(lambda s: s[1] > 50000, employee_records)))