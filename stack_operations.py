import math


class Node:
    def __init__(self, d):
        self.data = d
        self.next = None


class MyStack:
    def __init__(self):
        self.head = None
        self.sz = 0

    def push(self, x):
        temp = Node(x)
        temp.next = self.head
        self.head = temp
        self.sz = self.sz + 1

    def size(self):
        return self.sz

    def peek(self):

        if self.head == None:
            return math.inf
        return self.head.data

    def pop(self):
        if self.head == None:
            return math.inf
        res=self.head.data
        self.head=self.head.next
        self.sz=self.sz-1

        return res


    def __str__(self):
        res=[]
        current=self.head
        while current:
            res.append(current.data)
            current=current.next

        return str(res)


if __name__ == '__main__':

    s=MyStack()
    s.push(10)
    s.push(20)
    s.push(40)
    print(s.peek())
    print(s)