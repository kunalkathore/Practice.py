# Question no 1: What is the output of the following code snippet?
list_a = [1, [1, 2, 3], 4]
list_b = list_a[1]
list_b += [5]
list_b = list_b + [6]
print(list_b)
print(list_a)
print(id(list_a[2]) == id(list_b))


# Question no 2: What is the output of the following code snippet?
continents_1 = ["Asia", "Europe"]
continents_2 = continents_1
continents_1 = continents_1 + ["Africa"]
print("Continents list 1 : " + str(continents_1))
print("Continents list 2 : " + str(continents_2))


# Question no 3: What is the output of the following code snippet?
a = 13
b = 17
list_a = [5, 7, 11]
list_b = list_a
list_a = list_a + [a]
print(list_a)
list_a = [b] + list_a
print(list_a)
print(id(list_a) == id(list_b))