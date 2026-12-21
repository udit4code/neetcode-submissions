class MinStack:

    def __init__(self):
        self.stack = [ ]        

    def push(self, val: int) -> None:
        if not self.stack:
            self.stack.append((val, val))
            return
        top_item = self.stack[-1]
        self.stack.append((val, min(top_item[1], val)))

    def pop(self) -> None:
        if self.stack:
            self.stack.pop(-1)

    def top(self) -> int:
        assert len(self.stack) > 0, "stack is empty!"
        return self.stack[-1][0]
        

    def getMin(self) -> int:
        assert len(self.stack) > 0, "stack is empty!"
        return self.stack[-1][1]
        
