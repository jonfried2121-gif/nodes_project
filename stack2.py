class Stack(list):
    def is_empty(self):
        return len(self) == 0

    def peek(self):
        if self.is_empty:
            return None
        return self[-1]

    def push(self,val):
        self.append(val)

    def pop(self):
        return super().pop()

class ArrayStack(list):
    def __init__(self, n):
        self.n = n
        self.top =-1

    def is_empty(self):
        return len(self) == 0

    def peek(self):
        if self.is_empty():
            return None
        return self[-1]

    def push(self,val):
        if self.top < self.n -1:
            self.append(val)
            self.top += 1

    def pop(self):
        self.top -= 1
        return super().pop()





