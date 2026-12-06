list_a = [["mango", "banana", "grapes", "apple", "orange"], ["kiwi", "watermelon","papaya"]]
count = 0
for char in list_a:
    for num in char:
        count += 1
        print(len(num), count , num)

    '''
        Output:
            5 0 mango
            6 1 banana
            6 2 grapes
            5 3 apple
            6 4 orange
            6 5 kiwi
            6 6 watermelon
            6 7 papaya
    '''

'''

list_a = [["mango", "banana", "grapes", "apple", "orange"], ["kiwi", "watermelon","papaya"]]

for char in list_a:
    for num in char:
        list_a.index(char)
        print(len(num), char.index(num), num)
    
Output:
    5 0 mango
    6 1 banana
    6 2 grapes
    5 3 apple
    6 4 orange
    6 0 kiwi
    6 1 watermelon
    6 2 papaya

'''


'''

list_a = [["mango", "banana", "grapes", "apple", "orange"], ["kiwi", "watermelon","papaya"]]

for char in list_a:
    for num in char:
        print(len(num), list_a.index(char), char.index(num), num)

Output:
    5 0 0 mango
    6 1 1 banana
    6 2 2 grapes
    5 3 3 apple
    6 4 4 orange
    6 0 0 kiwi
    6 1 1 watermelon
    6 2 2 papaya
'''