class Solution:
    def isValid(self, s: str) -> bool:
        match = {"}": "{", ")": "(", "]": "["}
        stack = []
        open = ["(", "[", "{"]
        for char in s:
            if char in open:
                stack.append(char)
            elif char in match:
                if stack == []:
                    return False
                else:
                    popped = stack.pop()
                    if popped != match[char]:
                        return False
        if stack == []:
            return True
        else:
            return False


'''
Input: s = "[]"

Output: true
Example 2:  ([]) 

Input: s = "([{}])"

Output: true
Example 3:

Input: s = "[(])"

Output: false

'''
