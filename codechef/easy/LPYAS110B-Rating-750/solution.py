# cook your dish here
vowels="aeiouAEIOU"
count=0
s=input()
for i in s:
    if i in vowels:
        count+=1
print(count)    