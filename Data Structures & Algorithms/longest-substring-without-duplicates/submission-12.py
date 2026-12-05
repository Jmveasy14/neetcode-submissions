class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest = 0
        unique = set()

        if len(s) == 1:
            return 1
        
        left = 0
        right = 0
        while right < len(s):
            if s[right] not in unique:

                unique.add(s[right])
            else:
                
                while s[right] in unique and left < right:
                    unique.remove(s[left])
                    left+=1
                unique.add(s[right])
            cur_length = right - left + 1
            if cur_length > longest:
                longest = cur_length
            right+=1
        return longest
