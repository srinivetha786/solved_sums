# PRINTPATTERN

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

### Print Pattern

Everyone knows the $pyramid$. But ram wants to display the pattern like a pyramid with a number which will repeat the number in the $same$ $row$. i.e. If $N$ is number of rows, then print N number rows of pyramid.

### Input Format
- First line will contain $T$, number of testcases. Then the testcases follow.
- Each testcase contains of a single line of input, a single integer $N$, where N is number of rows
### Output Format

For each testcase, display the pattern of pyramid.

### Constraints
- 1 \leq N \leq 100
### Sample 1:
Input
Output
```
1 
5
```
```
        1                                                                                                     
       2 2                                                                                                    
      3 3 3                                                                                                   
     4 4 4 4                                                                                                  
    5 5 5 5 5
```

## Solution

**Language:** Python  
**Runtime:** 0.01 s  
**Memory:** N/A  
**Submitted:** 2026-12-26T14:17:58.080Z  

```py
# cook your dish here
t=int(input())
n=int(input())
for i in range(1,t+1):
    for j in range(1,n+1):
       print(" ".join([str(j)]*j))
```

---

[View on CodeChef](https://www.codechef.com/problems/PRINTPATTERN)