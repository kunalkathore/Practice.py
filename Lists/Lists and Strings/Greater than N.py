# Approach 1: Using a for loop
num_list = [1, 6, 32, 93, 71, -20, 30, -90, 50]

n = int(input("Enter a number: "))
new_list = []
for number in num_list:
    if number > n:
        new_list += [number]

print(new_list)



# Approach 2: Using list comprehension (your approach)
num_list = [1, 6, 32, 93, 71, -20, 30, -90, 50]

n = int(input("Enter a number: "))

result = [x for x in num_list if x > n]

print(result)




# Approach 3: Using filter()
num_list = [1, 6, 32, 93, 71, -20, 30, -90, 50]

n = int(input("Enter a number: "))

result = list(filter(lambda x: x > n, num_list))
print(result)



# Approach 4: Using generator expression
num_list = [1, 6, 32, 93, 71, -20, 30, -90, 50]
n = int(input("Enter a number: "))
result = (x for x in num_list if x > n)

for x in result:
    print(x)