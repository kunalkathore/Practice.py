list_1 = [11, 22, [33]]
list_2 = list_1[2]
list_2 += [44]

list_2 = list_2 + [55]

print(list_2)
print(list_1)
print(id(list_1[2]) == id(list_2))