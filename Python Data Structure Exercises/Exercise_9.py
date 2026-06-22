# Exercise 9: Extract Unique Dictionary Values to List
#Write a code to get all values from the dictionary and add them to a list but don’t add duplicates
speed = {'jan': 47, 'feb': 52, 'march': 47, 'April': 44, 'May': 52, 'June': 53, 'july': 54, 'Aug': 44, 'Sept': 54}
list=[]
for i in speed.values():
    list.append(i)
    