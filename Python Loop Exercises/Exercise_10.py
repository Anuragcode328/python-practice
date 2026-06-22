# Exercise 10. Print list in reverse order using a loop
list1 = [10, 20, 30, 40, 50]
size=len(list1)-1
a=[]
for i in range(size,-1,-1):
    a.append(list1[i])
print(a)