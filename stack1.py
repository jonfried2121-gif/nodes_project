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


# def summ(s1):
#     sumstack =0
#     s2 = Stack()
#     while not s1.is_empty():
#         x = s1.pop()
#         sumstack += x
#         s2.push(x)
#     while not s2.is_empty():
#         s1.push(s2.pop())
#     return sumstack


a=Stack()
a.push(2)
a.push(6)
a.push(22)
a.push(6)



# def biggest(s1):
#     s2 =Stack()
#     big = s1.pop
#     s2.append(big)
#     while not s1.is_empty():
#         x= s1.pop()
#         if x > big:
#             big = x
#         s2.push(x)
#     while not s2.is_empty():
#         s1.push(s2.pop())
#     return big
#
# print(biggest(a))

# def even(s1):
#     s2 = Stack()
#     count = 0
#     while not s1.is_empty():
#         s2.append(s1.pop())
#         count += 1
#     while not s2.is_empty():
#         s1.push(s2.pop)
#     if count % 2 == 0:
#         return True
#     return False
# print(even(a))

def times(s1,x):
    s2 = Stack()
    count = 0
    while not s1.is_empty():
        y = s1.pop()
        if y == x:
            count += 1
        s2.push(y)
    while not s2.is_empty():
        s1.push(s2.pop())
    return count
print(times(a,6))