# Exercise 3: Slice list into 3 equal chunks and reverse each chunk
sample_list = [11, 45, 8, 23, 14, 12, 78, 45, 89]
for i in range(0,len(sample_list),3):
    chunk=sample_list[i:i+3]
    print(chunk)
    print("After reversing it : ",chunk[::-1])