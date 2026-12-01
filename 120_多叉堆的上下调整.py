"""
给定多叉堆类和对应的插入、删顶函数，本题要求实现多叉堆上调和下调操作的对应函数
"""
class DHeapNode():
    def __init__(self, capacity) -> None:
        self.size = 0             # 规模
        self.capacity = capacity  # 容量
        self.data = [None] * (capacity)        # 数据元素数组

    # 算法6-7: 多叉堆的上调操作 SiftUpD(h, d, i)
    def SiftUpD(self, d, i):
        if i == 0:
            print("错误：根结点无法上调。")
            return
        elem = self.data[i]
        f = i // d if i // d == 0 else i // d - 1
        while f >= 0 and self.data[f] > self.data[i]:
            self.data[f], self.data[i] = self.data[i], self.data[f]
            i = f
            f = i // d if i // d == 0 else i // d - 1
        self.data[i] = elem

    # 算法6-8: 多叉堆的下调操作 SiftDownD(h, d, i)
    def SiftDownD(self, d, i):
        elem = self.data[i]
        c = i * d + 1
        while c < self.size:
            for j in range(1, d):
                if c + j < self.size and self.data[c + j] < self.data[c]:
                    c = c + j
            if self.data[c] >= elem:
                break
            self.data[i], self.data[c] = self.data[c], self.data[i]
            i = c
            c = i * d + 1
        self.data[i] = elem

    def InsertD(self, d, x):
        if self.size == self.capacity: # 堆已满
            print("错误：堆已满，无法插入。")
        else:
            last = self.size
            self.size += 1
            self.data[last] = x # 暂时将x放入最后一个元素的位置
            self.SiftUpD(d, last)

    def ExtractMinD(self, d):
        minkey = self.data[0] # 这是将要返回的最小元
        self.size -= 1
        last = self.size
        self.data[0] = self.data[last] # 暂时将删除前最后一个元素放入根的位置
        self.SiftDownD(d, 0) # 从根结点下调
        return  minkey

if __name__ == '__main__':
    capacity, d = [int(i) for i in input().split()[:2]]
    h = DHeapNode(capacity)
    list = [int(i) for i in input().split()]
    h.size = len(list)
    for i in range(len(list)):
        h.data[i] = list[i]
    x = int(input())
    h.InsertD(d, x)
    print("min = "+str(h.ExtractMinD(d)))
    for i in range(0,h.size):
        print(h.data[i],end=" ")