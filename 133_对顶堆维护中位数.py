"""
设需要维护一个可重集合，支持的操作有：初始化集合、向集合中插入一个元素、
查询集合的中位数（若有偶数个元素，则中位数为排序后中间两数的均值）、销毁集合。
试利用对顶堆的思想，写出上述四种操作的实现。
"""
import heapq

class Set:
    def __init__(self, capacity):
        self.small = []  # 存储较小一半数据的最大堆
        self.large = []  # 存储较大一半数据的最小堆
        self.size = 0
        self.capacity = capacity

def InitSet(set, capacity):
    set.small = []
    set.large = []
    set.size = 0
    set.capacity = capacity

def Insert(set, x):
    heapq.heappush(set.small, -x)
    heapq.heappush(set.large, -heapq.heappop(set.small))
    if len(set.small) < len(set.large):
        heapq.heappush(set.small, -heapq.heappop(set.large))
    set.size += 1

def GetMedian(set):
    if len(set.small) > len(set.large):
        median = -set.small[0]
    else:
        median = (-set.small[0] + set.large[0]) / 2
    return f"{median:.1f}"

def DestroySet(set):
    set.small = []
    set.large = []
    set.size = 0

if __name__ == '__main__':
    capacity = int(input())
    set = Set(capacity)
    commands_line = int(input())
    commands = []
    for _ in range(commands_line): commands.append(input())

    for command in commands:
        args = command.split()
        if args[0] == "I":
            Insert(set, int(args[1]))
        elif args[0] == "Q":
            print(GetMedian(set))
