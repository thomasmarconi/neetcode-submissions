class MinStack:

    def __init__(self):
        self.stack: list[tuple[int, int]] = []

    def push(self, val: int) -> None:
        min_val = min(self.stack[-1][1], val) if len(self.stack) > 0 else val
        self.stack.append((val, min_val))

    def pop(self) -> None:
        del self.stack[-1]

    def top(self) -> int:
        return self.stack[-1][0]
        

    def getMin(self) -> int:
        return self.stack[-1][1]
