# Exercise 7: Subset or Superset of another set
#Write a code to checks if one set is a subset or superset of another set. If found, delete all elements from that set
first_set = {27, 43, 34}
second_set = {34, 93, 22, 27, 43, 53, 48}
a=set()
if  len(first_set)>len(second_set):
    smaller,larger=second_set,first_set
else:
    smaller,larger=first_set,second_set
for item in smaller:
    if item in larger:
        a.add(item)
if a==smaller:
    print(smaller," is the subset and ",larger, "is the superset") 
smaller.clear()