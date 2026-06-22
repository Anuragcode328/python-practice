#Exercise 8: Filter List Against Dictionary Values
#Write a program to iterate a given list and check if a given element exists as a key’s value in a dictionary. If not, delete it from the list
roll_number = [47, 64, 69, 37, 76, 83, 95, 97]
sample_dict = {'Jhon': 47, 'Emma': 69, 'Kelly': 76, 'Jason': 97}

for i in roll_number[:]:  # Iterate over a copy of the list
    if i not in sample_dict.values():
        roll_number.remove(i)

print("After removing unwanted elements from list:", roll_number)