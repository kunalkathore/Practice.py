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










# approach 3: Using list slicing with a single line
import sys

def solve():
    # सारा इनपुट एक बार में पढ़ें
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    # पहला एलिमेंट n है, और बाकी लिस्ट के एलिमेंट्स हैं
    n = int(input_data)
    elements = input_data
    
    # पहले 3 और आखिरी 3 एलिमेंट्स को जोड़ें
    result = elements + elements
    
    # परिणाम प्रिंट करें
    print(result)

if __name__ == '__main__':
    solve()