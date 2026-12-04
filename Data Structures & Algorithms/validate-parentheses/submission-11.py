class Solution:
    def isValid(self, s: str) -> bool:
        closing = {')':'(', ']':'[','}':'{'}
        stack = []

        for char in s:
            if char in closing:
                if stack and closing[char] == stack[-1]:
                    stack.pop()
                else:
                    stack.append(char)
            else:
                stack.append(char)

        
        return not stack


        