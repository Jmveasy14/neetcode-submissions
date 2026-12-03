class Solution:
    def longestPalindrome(self, s: str) -> str:
        longest = ""
    
        for i in range(len(s)):
            r = i
            l = i
            while l>=0 and r < len(s) and s[r] == s[l]:
                
                r+=1
                l-=1
            sub = s[l+1:r]
            if len(sub) > len(longest):
                longest = sub
            
            r = i +1
            l = i
            while l>=0 and r < len(s) and s[r] == s[l]:
                r+=1
                l-=1
            sub = s[l+1:r]
            if len(sub) > len(longest):
                longest = sub
            
        
        return longest