# Assignment 1: Unique Numbers
# Task: Create a set with some duplicate numbers (e.g., {1, 2, 2, 3, 4, 4, 5}). Print the set to show how duplicates are automatically removed.
numbers= {1, 2, 2, 3, 4, 4, 5}
print(numbers)

# Assignment 2: Set Operations
# Task: Create two sets: A = {1, 2, 3, 4} B = {3, 4, 5, 6}
# Print their:

# Union (all unique elements from both sets)
# Intersection (elements common to both sets)
# Difference (elements in A but not in B)

A = {1, 2, 3, 4}; B = {3, 4, 5, 6}

print(A.union(B))
print(A.intersection(B))
print(A.difference(B))


# Assignment 3: Adding & Removing
# Task: Create a set {2, 4, 6}. Add the number 8 to the set, then remove the number 4. Print the updated set.

number={2, 4, 6}
number.add(8)
number.remove(4)
print(number)

# Assignment 4: Membership Check
# Task: Check if a specific number (e.g., 5) exists in the set {1, 2, 3, 4, 5} using the in keyword. Print True or False.
ls={1,2,3,45,5,6,7,8,9,10}
num=int(input("Enter the number : "))
print(num," Exist in list ",num in ls)

# Assignment 5: Convert List to Set
# Task: Convert a list with duplicates into a set to remove duplicates

numbers = [1, 2, 2, 3, 4, 4, 5]

# Convert list to set (removes duplicates automatically)
unique_numbers = set(numbers)

print("Original list:", numbers)
print("Set (duplicates removed):", unique_numbers)
