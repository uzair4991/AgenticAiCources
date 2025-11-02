# Assignment 1: Student Names
students = ['Ali', 'Sara', 'Uzair', 'Ayesha', 'Bilal']

# Add one new name
students.append('Hadisa')

# Remove one existing name
students.remove('Sara')

print("Updated student list:", students)


# Assignment 2: Shopping List
grocery = ['milk', 'bread', 'eggs', 'rice', 'sugar']

# Replace 'milk' with 'butter'
grocery[0] = 'butter'

print("Updated grocery list:", grocery)


# Assignment 3: Sorting Practice
numbers = [25, 5, 40, 10, 30]

print("Before sorting:", numbers)

numbers.sort()

print("After sorting:", numbers)


# Assignment 4: Favorite Movies
movies = ['Inception', 'Avengers', 'Interstellar', 'Joker']

print("First two movies:", movies[:2])
print("Last movie:", movies[-1])
print("Total number of movies:", len(movies))


# Assignment 5: Sum of Numbers
numbers = [5, 10, 15, 20]

total_sum = sum(numbers)
average = total_sum / len(numbers)

print("Sum of numbers:", total_sum)
print("Average of numbers:", average)
