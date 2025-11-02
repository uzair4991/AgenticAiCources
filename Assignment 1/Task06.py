# Assignment 1: Favorite Fruits
# Task: Create a tuple of 5 fruits and print:

# The first fruit
# The last fruit
# The total number of fruits
fruits=("Apple","Banana","Strawberry","Barry","Watermelon")
print(fruits[0])
print(fruits[-1])


# Assignment 2: Tuple of Marks
# Task: Make a tuple marks = (78, 82, 90, 67, 88). Print the highest and lowest marks using the max() and min() functions.
marks= (78, 82, 90, 67, 88)
print(max(marks))
print(min(marks))



# Assignment 3: Tuple Slicing
# Task: Create a tuple of 10 numbers and print:
# The first 3 numbers
# The last 3 numbers
# The middle 4 numbers
numbers= (78, 82, 90, 67, 88,5,6,7,49,90)
print(numbers[0],numbers[1],numbers[2])
print(numbers[-1],numbers[-2],numbers[-3])
print(numbers[3],numbers[4],numbers[5],numbers[6])



# Assignment 4: Tuple Indexing
# Task: Create a tuple of city names and print:
# The city at index 2
# The city at index -1 (which is the last city)
Cities= ('Karachi','Lahore','Multan','Islamabad')
print(Cities[2])
print(Cities[-1])

# Assignment 5: Count & Find in Tuple
# Task: Create a tuple with repeating colors: ('red', 'blue', 'red', 'green', 'red'). Print how many times "red" appears in the tuple and find its first index.
colors= ('red', 'blue', 'red', 'green', 'red')

print(colors.count('red'))
print(colors.index('red'))
