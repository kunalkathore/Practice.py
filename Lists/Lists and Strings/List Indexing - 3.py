#Approach 3: Using tuple unpacking explicitly 
n = int(input())
t = int(input())

numbers = []
for i in range(n):
    numbers += [int(input())]
for j in range(t):
    k = int(input())
    print(numbers[k])