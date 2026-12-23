# Move Zeroes

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an integer array `nums`, move all `0`'s to the end of it while maintaining the relative order of the non-zero elements.

 **Note** that you must do this in-place without making a copy of the array.

 

Original
Python3
 **Example 1:** 

```
Input: nums = [0,1,0,3,12]
Output: [1,3,12,0,0]

```

 **Example 2:** 

```
Input: nums = [0]
Output: [0]

```

 

 **Constraints:** 

- `1 <= nums.length <= 104`
- `-231 <= nums[i] <= 231 - 1`

 

 **Follow up:** Could you minimize the total number of operations done?

## Solution

**Language:** Python  
**Runtime:** 339 ms (beats 9.45%)  
**Memory:** 20.3 MB (beats 51.11%)  
**Submitted:** 2026-12-23T15:22:08.243Z  

```py
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        count = nums.count(0)

        for i in range(count):
            nums.remove(0)

        for i in range(count):
            nums.append(0)       
        
```

---

[View on LeetCode](https://leetcode.com/problems/move-zeroes/)