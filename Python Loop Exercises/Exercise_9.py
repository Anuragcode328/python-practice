# Exercise 9. Print elements from a list present at odd index positions
my_list = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
odd_list=[]
for i in range(1,11,2):
    odd_list.append(my_list[i])
print(odd_list)
# range(start, stop, step ---> Work on indices
# for item in my_list[1::2]: ---> my_list[start:stop:step]  work on values  
