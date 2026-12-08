numbers = [13, 15, 17, 19, 22, 24]
count = 0
for i in range(len(numbers)):
    if (numbers[i] % 2 == 0):
        count = count + 1
print(count)


'''
for num in numbers:
    if num % 2 == 0:
        count += 1
print(count)

'''