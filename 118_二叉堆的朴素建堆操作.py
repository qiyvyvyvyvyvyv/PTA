"""
给定二叉堆类和对应的上调函数，本题要求实现二叉堆朴素建堆操作的对应函数
"""
class BinaryHeapNode():
    def __init__(self, capacity) -> None:
        self.data = []   # 数据元素数组
        self.size = 0    # 规模
        self.capacity = capacity # 容量
        for i in range(capacity+1): # 位置0不使用
            self.data.append(None)

    def SiftUp(self, i):
        elem = self.data[i]
        while i > 1 and elem < self.data[i//2]: # 当前结点小于其父结点
            self.data[i] = self.data[i//2]
            i //= 2
        self.data[i] = elem

    # 算法6-5：二叉堆的朴素建堆操作 MakeHeapUp(h)
    def MakeHeapUp(self):
        for i in range(1, self.size+1):
            self.SiftUp(i)


#  以 list 中所有元素创建一个优先级队列 pq
def MakePQueue(h, list):
    for i in range(len(list)):
        h.data[i+1] = list[i] # 复制list到pq中
    h.size = len(list)
    h.MakeHeapUp() # 朴素建堆

if __name__ == '__main__':
    capacity = int(input())
    h = BinaryHeapNode(capacity)
    list = [int(i) for i in input().split()]
    MakePQueue(h, list)
    for i in range(1,h.size+1):
        print(h.data[i],end=" ")