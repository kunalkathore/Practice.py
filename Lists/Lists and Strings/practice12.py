cars_1 = ["Jaguar"]
cars_2 = ["Ferrari", cars_1]

cars_1 = cars_1 + ["Ambassador"]
print(cars_1)
print(cars_2)


#expected output:
    #['Jaguar', 'Ambassador']
    #['Ferrari', ['Jaguar']]