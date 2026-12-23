from collections import deque, defaultdict 
queue = deque(['Amit', 'Priya']) 
queue.append('Rahul') 
print(queue.popleft()) 
print(list(queue)) 
groups = defaultdict(list) 
for name, dept in [('Amit', 'IT'), ('Priya', 'HR'), 
                   ('Rahul', 'IT')]: 
    groups[dept].append(name) 
print(dict(groups)) 

customer_support_queue = deque(['Guy1'])
customer_support_queue.append('Guy2')
print(customer_support_queue)

groups = defaultdict(list)
for name, dept in [('Joe','IT'),('John','IT'),('Bob','HR'),('Frank','IT'),('Guy5','HR')]:
    groups[dept].append(name)
print(dict(groups)) 