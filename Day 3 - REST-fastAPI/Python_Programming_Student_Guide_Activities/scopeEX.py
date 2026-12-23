count = 10 
 
def demo(): 
    count = 20 
    print(count) 
 
demo() 
print(count) 
 
def outer(): 
    n = 0 
    def increment(): 
        nonlocal n 
        n += 1 
        return n 
    return increment 
 
step = outer() 
print(step(), step()) 