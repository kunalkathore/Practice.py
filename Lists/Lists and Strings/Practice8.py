string_1 = "Rose"
string_2 = "Marigold"

flowers_1 = ["Jasmine", "Lotus"]
flowers_2 = flowers_1

flowers_1 = flowers_1 + [string_1]
print(flowers_1)

flowers_2 = [string_2] + flowers_2
print(flowers_2)
print(id(flowers_1) == id(flowers_2))