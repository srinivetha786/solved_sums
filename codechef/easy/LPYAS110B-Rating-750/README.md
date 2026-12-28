# LPYAS110B - Rating 750

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Count Vowels

Write a program that uses a while loop to find no. of vowels in given input string of lowercase latin letters.

 **Note:** Vowels in lowercase latin letters are: **a**, **e**, **i**, **o** and **u**.

### Input Format
- The only line of input contains a string.
### Output Format
- The only line of output contains a single integer - The count of vowels in the input string.
### Sample 1:
Input
Output
```
codechef
```
```
3
```
### Explanation:

codechef has 3 vowels: **o**, **e** and another **e**

## Solution

**Language:** Python  
**Runtime:** 0.01 s  
**Memory:** N/A  
**Submitted:** 2026-12-28T15:12:23.740Z  

```py
# cook your dish here
vowels="aeiouAEIOU"
count=0
s=input()
for i in s:
    if i in vowels:
        count+=1
print(count)    
```

---

[View on CodeChef](https://www.codechef.com/problems/LPYAS110B)