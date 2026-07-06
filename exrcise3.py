import exercise2

class Node:
    def __init__(self,data):
        self.data= data
        self.next = None

class LList:
    def __init__(self):
        self.head = None

    def summ(self):
        current = self.head
        summ =0
        while current:
            summ += current.data
            current = current.next
        return summ

    def str_int(self,s):
        current = self.head
        s1 = exercise2.LinkedList()
        s2 = exercise2.LinkedList()
        while current:
            if isinstance(current.data,str):
                s1.append(current.data)
            elif isinstance(current.data,int):
                s2.append(current.data)
            current = current.next
        return s1,s2

    @staticmethod
    def merge(s1,s2):
        s3 = exercise2.LinkedList()
        current1= s1.head
        current2 = s2.head
        while current1 or current2:
            s3.append(current1.data)
            s3.append(current2.data)
            current1 = current1.next
            current2 = current2.next
        return s3

    @staticmethod
    def is_sorted(s1):
        current = s1.head
        while current.next:
            if current.data > current.next.data:
                return False
            current = current.next
        return True

    @staticmethod
    def delete(s1,n):
        current = s1.head
        while current.next:
            if current.next.data == n:
                current.next = current.next.next
            current = current.next

    @staticmethod
    def only_onetime(self,s1):
        s2 = exercise2.LinkedList()
        current1 = s1.head
        while current1:
            current2 = current1.next
            while current2:
                if current1.data == current2:
                    break
            s2.append(current1)
            current1 = current1.next
    # @staticmethod
    # def reverse(s1):
    #     current = s1.head
    #     while



