list_a = ["Good", "Evening"]
list_b = ["Good", "Evening"]

is_same = (id(list_b) == id(list_a))
print(is_same)