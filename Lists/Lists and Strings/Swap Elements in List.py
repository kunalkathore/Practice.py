# approach1 : Swap Elements in List
L = [1, "two", 9, 5.09, "Three", -558, "four", -93.7, "six"]
i1, i2 = int(input()), int(input())
L[i1], L[i2] = L[i2], L[i1]
print(L)




#Approach 2: Using a temporary variable
L = [1, "two", 9, 5.09, "Three", -558, "four", -93.7, "six"]
i1, i2 = int(input()), int(input())
temp = L[i1]
L[i1] = L[i2]
L[i2] = temp
print(L)



#Approach 3: Using tuple unpacking explicitly
L = [1, "two", 9, 5.09, "Three", -558, "four", -93.7, "six"]
i1 = int(input())
i2 = int(input())
a = L[i2]
b = L[i1]
L[i1] = a
L[i2] = b
print(L)