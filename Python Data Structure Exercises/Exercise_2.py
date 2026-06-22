#Exercise 2: Remove and add item in a list
#Write a program to remove the item present at index 4 and add it to the 2nd position and at the end of the list.
list1 = [54, 44, 27, 79, 91, 41]
list1.pop(4)
print("List after removing item at index 4 : ",list1)
list1.insert(2,91)
print("List after adding element at index 2 : ",list1)
list1.insert(6,91)
print("List after adding item at last index : ",list1)