from array import array 
marks = array('i', [70, 85, 90]) 
marks.append(95) 
marks[0] = 75 
print(marks.tolist()) 
print(marks[1:3].tolist()) 
marks.remove(85) 
print(sum(marks) / len(marks)) 

temperatures = array('f', [70.5, 82.3, 61.7])
print(max(temperatures))
print(min(temperatures))
print(sum(temperatures)/len(temperatures))