class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def is_empty(self):
        if self.head is None:
            return True
        return False

    def push(self,n):
        new_node = Node(n)
        new_node.next = self.head
        self.head = new_node

    def append(self,n):
        current_node = self.head
        while current_node:
            current_node = current_node.next
        current_node.next= Node(n)

    def delete_first(self):
        give = self.head
        self.head =self.head.next
        return give

    @staticmethod
    def delete_after(node):
        current = node
        current.next = current.next.next
        return node.next

    def find(self,n):
        current = self.head
        while current:
            if current.data == n:
                return current
            current = current.next
        return None

    def length(self):
        current = self.head
        summ = 0
        while current:
            summ += 1
            current = current.next
        return summ

    def print_list(self):
        current = self.head
        while current:
            print(current.data,end=" ")
            current= current.next
        print("none")

    def find_index(self,i):
        current = self.head
        count = 0
        while current:
            if count == i:
                return current.data
            count += 1
            current = current.next
        return None


