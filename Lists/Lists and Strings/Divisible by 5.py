n = int(input())
result = []
for _ in range(n):
    num = int(input())
    if num % 5 == 0:
        result.append(num)
print(result)