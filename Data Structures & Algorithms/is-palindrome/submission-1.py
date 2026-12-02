class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join(char.lower() for char in s if char.isalnum())
        if s == "":
            return True
        left = 0
        right = len(s) - 1
        leftChar = s[left]
        rightChar = s[right]
        
        while left < right:
            if leftChar == rightChar:
                left += 1
                leftChar = s[left]
                right -= 1
                rightChar= s[right]
            else:
                return False
        return True

        