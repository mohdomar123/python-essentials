from collections import deque


class Stack:
    def __init__(self,q1,q2):
        self.q1=deque()
        self.q2=deque()

    def push(self,x):
        self.q2.append(x)
        while self.q1:
            self.q2.append(self.q1.popleft())
            self.q1 , self.q2 = self.q2 , self.q1

    def pop(self):
        if self.q1:
            self.q1.popleft()

    def top(self):
        if self.q1:
            return self.q1[0]
        else:
            return None

    def size(self):
        return len(self.q1)

if __name__ == '__main__':
    q1=[10,20,40,50]
    q2=[100,120,160]

