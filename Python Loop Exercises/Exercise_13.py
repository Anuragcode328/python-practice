# Exercise 13.  Write a program to count the total number of digits in a given integer using a while loop.
a=int(input("Enter a number : "))
count=0
while(a!=0):
    a=a//10
    count=count+1
print("Total Digits are : ",count)

