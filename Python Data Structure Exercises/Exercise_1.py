# Exercise 1: List Creation using two lists
# Write a code to create a new list using odd-indexed elements from the first list and even-indexed elements from the second
# Given two lists, l1 and l2, write a program to create a third list l3 by picking an odd-index element from the list l1 and even index elements from the list l2.
l1 = [3, 6, 9, 12, 15, 18, 21]
l2 = [4, 8, 12, 16, 20, 24, 28]
a=[]
b=[]
l3=[]
for i in range(0,len(l1)):
    if i%2!=0:
        a.append(l1[i])
for i in range(0,len(l2)):
    if i%2==0:
        b.append(l2[i])
print(a)
print(b)
l3=a+b
print(l3)
