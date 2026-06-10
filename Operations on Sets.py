#Write a program to create a set and perform the following operations on that set- 1. Create a set with integer elements 2. Create a set with mixed data type elements 3. Create another set with elements - 1, 2, 3, 4, 3, 2 4. Create a set from a list with elements - [1, 2, 3, 2] 5. Print the set after removing the first element from this set - [0, 1, 3, 4, 5]
#1. Create a set with integer elements
integer_set = {1, 2, 3, 4, 5}
print("Set with integer elements:", integer_set)
#2. Create a set with mixed data type elements
mixed_set = {1, "Hello", 3.14, True}
print("Set with mixed data type elements:", mixed_set)
#3. Create another set with elements - 1, 2, 3, 4, 3, 2
another_set = {1, 2, 3, 4, 3, 2}
print("Set with duplicate elements (duplicates will be removed):", another_set)
#4. Create a set from a list with elements - [1, 2, 3, 2]
list_set = set([1, 2, 3, 2])
print("Set created from a list:", list_set)
#5. Print the set after removing the first element from this set - [0, 1, 3, 4, 5]
# Note: Sets are unordered collections, so we cannot directly remove the "first" element.
# Instead, we will remove an arbitrary element using the pop() method.
if list_set:
    removed_element = list_set.pop()
    print(f"Set after removing an arbitrary element ({removed_element}):", list_set)