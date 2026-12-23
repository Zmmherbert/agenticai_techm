for i in range(1,6):
    print(i)

import sys
print(sys.getsizeof(range(1000000)))
print(sys.getsizeof(list(range(1000000))))

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(a|b)
print(a&b)
print(a-b)
print(a^b)

employee = {
    'id': 101,
    'name': 'Joe',
    'salary': 75000
}

employees = [
    employee,
    {
        'id': 102,
        'name': 'Bob',
        'salary': 85000
    }
]

print(employees[1])