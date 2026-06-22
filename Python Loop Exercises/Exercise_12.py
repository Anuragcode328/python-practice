# Exercise 12. Write a program that counts the total number of vowels and consonants in a given sentence, ignoring spaces and special characters.
a="Loops are Fun!"
count_vowel=0
count_consonant=0
vowel="aeiou"
for i in a.lower():
    if i in vowel:
        count_vowel=count_vowel+1
    elif i.isalpha():
        count_consonant=count_consonant+1
print("Vowels : ",count_vowel)
print("Consonant : ",count_consonant)