class Solution:
    def longestPalindrome(self, s: str) -> str:
        longest = ""
        for i in range(len(s)):
            for j in range(i,len(s)):
                window = s[i:j+1]
                if s[i:j+1] == window[::-1] and len(window) > len(longest):
                    longest = s[i:j+1]
        
        return longest
