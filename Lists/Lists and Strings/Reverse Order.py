# approach 1: Using list slicing
n = int(input())
items = []
for _ in range(n):
    item = input()
    items += [item]
    
for s in reversed(items):
    print(s)







# approach 2: Using list comprehension
n = int(input())
list_a = []

for i in range(n):
    value = input()  # Read the list inputs
    list_a += [value]

for i in range(n):
    print(list_a[n-i-1])