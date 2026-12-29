def findMaxConsecutiveOnes(nums):
   # write code here...
    count=0
    max=0
    for i in range (len(nums)):
        if nums[i]==1:
            count=count+1
               
            if count>max:
                max=count
        else:
            count=0
            
    return max       
               