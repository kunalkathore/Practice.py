# approach 1: Using list slicing
n = int(input())

list_a = []
for i in range(n):
    value = input("Enter a value: ")
    list_a += [value]

print(list_a[:3] + list_a[-3:])






# approach 2: Using list comprehension
n = int(input())

list_a = []
for i in range(n):
    value = input()
    list_a += [value]

new_list = list_a[:3] + list_a[n-3:]
print(new_list)