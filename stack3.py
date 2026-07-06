class Stack(list):
    def is_empty(self):
        return len(self) == 0

    def peek(self):
        if self.is_empty:
            return None
        return self[-1]

    def push(self, val):
        self.append(val)

    def pop(self):
        return super().pop()


def merge(s1,s2):
    c1=Stack()
    news= Stack()

    while  not s1.is_empty() and not s2.is_empty():
        x= s1.pop()
        y= s2.pop()
        if x < y:
            c1.push(x)
        else:
            c1.push(y)

    if not s1.is_empty():
        while not s1.is_empty():
            c1.push(s1.pop())

    elif not s2.is_empty():
        while not s2.is_empty():
            c1.push(s2.pop())

    while not c1.is_empty():
        news.push(c1.pop())


class ArrayStack(list):
    def __init__(self, n):
        super().__init__()
        self.n = n

    def is_empty(self):
        return len(self) == 0

    def peek(self):
        if self.is_empty():
            return None
        return self[-1]

    def push(self,val):
        if len(self) == self.n:
            super().pop(0)
            self.append(val)

    def pop(self):
        return super().pop()






