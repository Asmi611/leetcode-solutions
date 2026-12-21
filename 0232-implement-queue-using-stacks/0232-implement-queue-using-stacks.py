class MyQueue:
    def __init__(self):
        self.inp = [] 
        self.out = [] 
    def push(self, x):
        self.inp.append(x)
    def _move(self):
        if not self.out: 
            while self.inp:
                self.out.append(self.inp.pop())
    def pop(self):
        self._move()
        return self.out.pop()
    def peek(self):
        self._move()
        return self.out[-1]
    def empty(self):
        return not self.inp and not self.out
# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()