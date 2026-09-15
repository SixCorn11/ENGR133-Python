# Prompt the user for two strings
string1 = input("Enter the first string: ")
string2 = input("Enter the second string: ")

# Convert to lowercase and remove all spaces (before, after, and within)
string1 = string1.lower().replace(" ", "")
string2 = string2.lower().replace(" ", "")

# Convert each processed string to a set of characters
set1 = set(string1)
set2 = set(string2)

# Determine the character relationships between the two sets
common_chars = set1 & set2
unique_to_first = set1 - set2
unique_to_second = set2 - set1

# Print each result as a sorted list of characters
print("Characters in first string:")
print(" ", sorted(set1))

print("Characters in second string:")
print(" ", sorted(set2))

print("Characters in both strings:")
print(" ", sorted(common_chars))

print("Characters in the first string but not the second:")
print(" ", sorted(unique_to_first))

print("Characters in the second string but not the first:")
print(" ", sorted(unique_to_second))