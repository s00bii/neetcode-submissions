class MinStack:

    def __init__(self):
        self.stack = []
        self.minStorage = []
        self.minStorage.append(float('inf'))



    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.stack and self.minStorage[-1] >= val:
            self.minStorage.append(val)
        

    def pop(self) -> None:
        if self.stack[-1] == self.minStorage[-1] :
            self.minStorage.pop()
        self.stack.pop()
        

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        return self.minStorage[-1]
    


        
