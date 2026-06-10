#Write a program to find the intersection of two sets. Set1 = {green, blue} Set2 = {blue, yellow}
# Define the two sets
set1 = {"green", "blue"}
set2 = {"blue", "yellow"}

# Find the intersection
intersection = set1 & set2
print("Intersection of the two sets:", intersection)
set3=set1.intersection(set2)
print("Intersection of the two sets using method:", set3)