#Write a program to create an array with the following elements - [1, 3, 5, 3, 7, 9, 3]. Then find the number of occurrences of number 3 in the array. Also, print the reversed array.
# Create the array
import array
arr = array.array('i', [1, 3, 5, 3, 7, 9, 3])
print("Original array:", arr)
# Find the number of occurrences of number 3
count = arr.count(3)
print("Number of occurrences of 3:", count)
# Print the reversed array
print("Reversed array:", arr[::-1])