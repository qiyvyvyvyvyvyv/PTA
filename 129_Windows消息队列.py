"""
消息队列是Windows系统的基础。对于每个进程，系统维护一个消息队列。
如果在进程中有特定事件发生，如点击鼠标、文字改变等，系统将把这个消息连同表示此消息优先级高低的正整数（称为优先级值）加到队列当中。
同时，如果队列不是空的，这一进程循环地从队列中按照优先级获取消息
请注意优先级值低意味着优先级高。
请编辑程序模拟消息队列，将消息加到队列中以及从队列中获取消息
"""
def simulate_message_queue(n, commands):
    min_heap = MinHeap(n + 1)
    for command in commands:
        command = command.split()
        if command[0] == 'PUT':
            min_heap.Insert(command[1], command[2])
        elif command[0] == 'GET':
            re = min_heap.ExtractMin()
            if re is not None:
                print(re[0])
            else:
                continue

class MinHeap:
    def __init__(self, capacity):
        self.data = [0]
        self.size = 0
        self.capacity = capacity

    def ShiftUp(self, i):
        while i > 1 and self.data[i][1] < self.data[i // 2][1]:
            self.data[i], self.data[i // 2] = self.data[i // 2], self.data[i]
            i //= 2

    def ShiftDown(self, i):
        while 2 * i <= self.size:
            j = 2 * i
            if j + 1 <= self.size and self.data[j + 1][1] < self.data[j][1]:
                j += 1
            if self.data[i][1] <= self.data[j][1]:
                break
            self.data[i], self.data[j] = self.data[j], self.data[i]
            i = j

    def Insert(self, msg, priority):
        self.data.append((msg, priority))
        self.size += 1
        self.ShiftUp(self.size)

    def ExtractMin(self):
        if self.size == 0:
            print("EMPTY QUEUE!")
            return None
        minPoint = self.data[1]
        self.data[1] = self.data[self.size]
        self.size -= 1
        self.data.pop()
        if self.size > 1:
            self.ShiftDown(1)
        return minPoint



if __name__ == '__main__':
    n = int(input())
    commands = []
    for _ in range(n):
        commands.append(input())
    simulate_message_queue(n, commands)