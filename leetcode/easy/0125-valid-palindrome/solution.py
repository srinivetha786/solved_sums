class Solution:
    def isPalindrome(self, s: str) -> bool:
        a=s.lower()
        b=""
        c=""
        for i in a:
            if i.isalnum():
                b=i+b
                c=c+i

        if b!=c:
            return False
        return True            

   
       