class Circularlist:

    def __init__(self, c):
        self.cap = c
        self.size = 0
        self.front = 0
        self.l = [None] * c

    def getFront(self):

        if self.size == 0:
            return None
        else:
            return self.l[self.front]

    def getRear(self):

        if self.size == 0:
            return None

        else:
            rear = [self.front + self.size - 1] % self.cap

    def enque(self, x):

        if self.size == self.cap:
            return

        else:
            rear = (self.size + self.front - 1) % self.cap
            rear = (rear + 1) % self.cap

        self.l[rear] = x
        self.size = self.size + 1

    def deque(self):

        if self.size == 0:
            return None
        else:
            res = self.l[self.front]
            self.front = (self.front + 1) % self.cap
            self.size = self.size - 1
            return res
