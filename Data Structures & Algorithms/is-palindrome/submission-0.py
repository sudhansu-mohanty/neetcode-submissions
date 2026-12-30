class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean = "".join(c for c in s if c.isalnum()).lower()  # Hello123
        if clean == clean[::-1]:
            return True
        else:
            return False