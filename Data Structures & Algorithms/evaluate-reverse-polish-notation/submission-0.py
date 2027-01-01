class Solution:
    def evalRPN(self, tokens: list[str]) -> int:  # [2,3,+,4,*]
        stack = []
        ops = {
            "+": lambda a, b: a + b,
            "-": lambda a, b: a - b,
            "*": lambda a, b: a * b,
            "/": lambda a, b: int(a / b),
        }
        for i in tokens:
            if i in ops:
                second = stack.pop()  # 3
                first = stack.pop()  # 2
                # because stack is populated to [2,3] when they are recokned as numbers in the else statement
                stack.append(ops[i](first, second))
            else:
                stack.append(int(i))

        return stack[-1]
