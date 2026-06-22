# Exercise 15. Find largest and smallest digit in a number
a=int(input("Enter a number : "))
largest=0
lowest=9
while(a!=0):
    b=a%10
    a=a//10
    if  b>largest:
        largest=b
    if  b<lowest:
        lowest=b
print("Lowest : ",lowest)
print("Largest : ",largest)