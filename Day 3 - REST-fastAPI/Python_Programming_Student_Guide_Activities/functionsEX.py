def total(price, qty=1): 
    return price * qty 
 
print(total(250, 3)) 
print(total(price=250)) 
 
def average(*marks): 
    return sum(marks) / len(marks) if marks else 0 
 
print(average(70, 80, 90)) 
 
def profile(**details): 
    return details 
 
print(profile(name='Amit', dept='IT'))

def invoice_total(base_price, tax_percentage=0):
    return base_price + (base_price * tax_percentage / 100)

print(invoice_total(100))
print(invoice_total(100, 5))