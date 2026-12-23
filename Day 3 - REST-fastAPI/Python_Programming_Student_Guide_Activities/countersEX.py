from collections import Counter 
votes = ['Python', 'Java', 'Python', 'C#', 'Python'] 
counts = Counter(votes) 
print(dict(counts)) 
print(counts.most_common(2)) 
print(counts['Go']) 
counts.update(['Java', 'Java']) 
print(dict(counts)) 
print(counts.total())

sentence = "This is a sentence that is not going to have many repeated words"
new_counts = Counter(sentence.lower().split())
print(dict(new_counts))