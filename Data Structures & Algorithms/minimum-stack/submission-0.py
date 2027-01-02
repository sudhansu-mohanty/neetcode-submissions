class MinStack:

    def __init__(self):
        self.main = []
        self.minimum = []

    def push(self, val: int) -> None:
        if self.minimum == []:
            self.main.append(val)
            self.minimum.append(val)
        else:
            self.minimum.append(min(val, self.minimum[-1]))
            self.main.append(val)

    def pop(self) -> None:
        self.main.pop()
        self.minimum.pop()

    def top(self) -> int:
        return self.main[-1]

    def getMin(self) -> int:
        return self.minimum[-1]
