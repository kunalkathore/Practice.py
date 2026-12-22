x = ["b", "c"]
list_a = ["a", x]

x += ["d"]
a = list_a[1]
a[1] = "d"
print(list_a) 