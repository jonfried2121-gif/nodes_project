class Queue:
    def __init__(self):
        self.list =[]

    def head(self):
        return self.list[0]

    def tail(self):
        return self.list[-1]

    def is_empty(self):
        return len(self.list) == 0

    def enqueue(self,val):
            self.list.append(val)

    def dequeue(self):
        if not self.is_empty():
           return self.list.pop(0)
        return 0
    def __str__(self):
        return f"{self.list}"

def difference(q):
    res = Queue()
    temp_q = Queue()
    prev = q.dequeue()
    while not q.is_empty():
        x = q.dequeue()
        res.enqueue(prev - x)
        temp_q.enqueue(prev)
        prev = x
    temp_q.enqueue(prev)
    while not temp_q.is_empty():
        q.enqueue(temp_q.dequeue())
    return res

a=Queue()
a.enqueue(5)
a.enqueue(3)
a.enqueue(5)
a.enqueue(-1)
a.enqueue(3)
a.enqueue(-3)
a.enqueue(-4)
a.enqueue(2)
# print(difference(a).dequeue())

def change(q:Queue, n1, n2):
    res = Queue()
    while not q.is_empty():
        temp = q.dequeue()
        if temp == n1:
            res.enqueue(n2)
        elif temp == n2:
            res.enqueue(n1)
        else:
            res.enqueue(temp)
    while not res.is_empty():
        q.enqueue(res.dequeue())
    return q
# print(change(a,3,5))

def pos_neg(q:Queue):
    pos= Queue()
    neg= Queue()
    while not q.is_empty():
        temp = q.dequeue()
        if temp > 0:
            pos.enqueue(temp)
        else:
            neg.enqueue(temp)

    while not pos.is_empty():
        q.enqueue(pos.dequeue())

    while not neg.is_empty():
        q.enqueue(neg.dequeue())
    return q
# print(pos_neg(a))

# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None
#
# class Queue:
#     def __init__(self):
#         self.head = None
#         self.tail = None
#
#     def is_empty(self):
#         return self.head is None
#
#     def enqueue(self,val):
#         new_node = Node(val)
#         if self.is_empty():
#             self.head = new_node
#             self.tail = new_node
#         else:
#             self.tail.next = new_node
#             self.tail = new_node
#
#     def dequeue(self):
#         if self.is_empty():
#             raise ValueError("is empty")
#         if self.head == self.tail:
#             self.tail = None
#             return self.head
#
#         temp = self.head.data
#         self.head = self.head.next
#         return temp
#
#     def head(self):
#         if self.is_empty():
#             return None
#         return self.head.data
#
#     def tail(self):
#         if self.is_empty():
#             return None
#         return self.tail.data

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

class Queue:
    def __init__(self):
        self.stack1 = Stack()
        self.stack2 = Stack()

    def is_empty(self):
        return self.stack1.is_empty()

    def tail(self):
        return self.stack1.peek()

    def head(self):
        while not self.stack1.is_empty():
            self.stack2.push(self.stack1.pop())
        h = self.stack2.pop()
        self.stack2.push(h)
        while not self.stack2.is_empty():
            self.stack1.push(self.stack2.pop())
        return h

    def enqueue(self,val):
        self.stack1.push(val)

    def dequeue(self):
        while not self.stack1.is_empty():
            self.stack2.push(self.stack1.pop())
        h = self.stack2.pop()
        while not self.stack2.is_empty():
            self.stack1.push(self.stack2.pop())
        return h






