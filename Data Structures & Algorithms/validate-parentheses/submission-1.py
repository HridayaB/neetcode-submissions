class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        bracketsMap = {')': '(', '}': '{', ']': '['}

        for char in s:
            if char in bracketsMap:
                if not stack or stack.pop() != bracketsMap[char]:
                    return False
            else:
                stack.append(char)
        
        return not stack