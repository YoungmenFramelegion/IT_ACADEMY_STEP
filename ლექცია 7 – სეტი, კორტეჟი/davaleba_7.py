# 1
# Ask the user to input a sequence and split it by spaces
sequence = input("Enter the sequence: ").split()

# Convert the sequence to a set and print it
unique_set = set(sequence)
print("Unique data (set):", unique_set)


# 2
# Ask the user to input a sequence and split it by spaces
sequence_frozen = input("Enter the sequence: ").split()

# Convert to frozenset (immutable set) and print it
immutable_set = frozenset(sequence_frozen)
print("Immutable unique data (frozenset):", immutable_set)

# 3
set_a = {"Python", "Java", "C++"}
set_b = {"C++", "JavaScript", "Go"}

# Combine the sets and convert the result into a tuple
union_tuple = tuple(set_a | set_b)
print("Combined tuple:", union_tuple)

# 4
# Ask the user to input a sequence of numbers
numbers_input = input("Enter a sequence of numbers: ").split()

# Save the input as a tuple
numbers_tuple = tuple(numbers_input)

# Use set to remove duplicates, then convert back to a list
unique_list = list(set(numbers_tuple))
print("List of unique elements:", unique_list)

# 5
students_data = [("Gega", 24), ("Gaga", 21), ("Goga", 19), ("Giga", 27), ("Gagi", 11)]

# Loop through the list and unpack the tuples
for name, age in students_data:
    print(f"Name: {name}, Age: {age}")

# 6
list1 = ["Irakli", "Giorgi", "Nona", "Oto"]
list2 = ["Kato", "Levani", "Nino", "Dato", "Irakli", "Nemo"]

# Find the common elements (intersection) using sets
match = list(set(list1) & set(list2))

print("Intersection:", match)
