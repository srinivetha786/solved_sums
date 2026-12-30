# Valid Anagram

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given two strings `s` and `t`, return `true` if `t` is an anagram of `s`, and `false` otherwise.

 

Original
Python3
 **Example 1:** 

 **Input:** s = "anagram", t = "nagaram"

 **Output:** true

 **Example 2:** 

 **Input:** s = "rat", t = "car"

 **Output:** false

 

 **Constraints:** 

- `1 <= s.length, t.length <= 5 * 104`
- `s` and `t` consist of lowercase English letters.

 

 **Follow up:** What if the inputs contain Unicode characters? How would you adapt your solution to such a case?

## Solution

**Language:** Python  
**Runtime:** 919 ms (beats 5.45%)  
**Memory:** 19.7 MB (beats 24.12%)  
**Submitted:** 2026-12-30T15:10:56.649Z  

```py
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False

        for i in s:
            a=s.count(i)
            b=t.count(i)

            if a!=b:
                return False
        
        return True

              
```

---

[View on LeetCode](https://leetcode.com/problems/valid-anagram/)