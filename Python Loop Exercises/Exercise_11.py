# Exercise 11. Reverse a string using a for loop (no slicing)
a="Python"
size=len(a)-1
reverse=""
for i in range(size,-1,-1):
    reverse=reverse+a[i]
print(reverse)