items = iter(['Amit', 'Priya']) 
print(next(items)) 
print(next(items)) 
print(next(items, 'Finished')) 
 
def countdown(n): 
    while n > 0: 
        yield n 
        n -= 1 
 
for value in countdown(3): 
    print(value)

n = 2
while n <= 20:
    print(n)
    n += 2