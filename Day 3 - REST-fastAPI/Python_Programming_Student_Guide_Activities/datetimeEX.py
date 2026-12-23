from datetime import date, datetime, timedelta, timezone 
start = date(2026, 12, 23) 
print(start + timedelta(days=7)) 
text = '25-12-2026' 
d = datetime.strptime(text, '%d-%m-%Y') 
print(d.strftime('%Y/%m/%d')) 
print((d.date() - start).days) 
now = datetime.now(timezone.utc) 
print(now.tzinfo) 

invoice_received_date = date(2026, 1, 1)
due_date = invoice_received_date + timedelta(days=30)
print(due_date)