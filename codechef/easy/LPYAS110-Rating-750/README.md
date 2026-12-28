# LPYAS110 - Rating 750

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Print factorial

Write a program that uses a while loop to find the factorial of a given number.

What is the Factorial of an integer $N$? A factorial is a function that multiplies a number by every number below it till 1. For example, the factorial of 3 represents the multiplication of numbers 3, 2, 1, i.e. 3! = 3 × 2 × 1 and is equal to 6.

Check sample input / output below for more clarity.

### Input Format

Your code will be checked on multiple different inputs.

Each input contains only 1 integer $N$.

### Output Format

For each test file, output only the integer which is Factorial of $N$.

You do not need to output anything else.

### Sample 1:
Input
Output
```
5
```
```
120
```
### Explanation:

Factorial of 5 = 1 *2* 3  *4* 5 = 120

## Solution

**Language:** Python  
**Runtime:** 0.01 s  
**Memory:** N/A  
**Submitted:** 2026-12-28T15:06:11.389Z  

```py
# cook your dish here
num=int(input())
fact=1
for i in range(1,num+1):
    fact*=i
print(fact)    
```

---

[View on CodeChef](https://www.codechef.com/problems/LPYAS110)