"""
给定二叉堆类，本题要求实现二叉堆上调、下调、插入、删顶四种操作的对应函数
"""
class BinaryHeapNode():
    def __init__(self, capacity) -> None:
        self.data = []   # 数据元素数组
        self.size = 0    # 规模
        self.capacity = capacity # 容量
        for i in range(capacity+1): # 位置0不使用
            self.data.append(None)

    # 算法6-1: 二叉堆的上调操作 SiftUp(h, i)
    def SiftUp(self, i):
        j = i // 2
        if j > 0 and self.data[i] < self.data[j]: # 需要上调交换
            self.data[i], self.data[j] = self.data[j], self.data[i]

    # 算法6-2: 二叉堆的下调操作 SiftDown(h, i)
    def SiftDown(self, i):
        left = 2 * i
        right = 2 * i + 1
        j = 0
        if left > self.size or self.data[left] == None: # 左孩子不存在
            return
        if right > self.size or self.data[right] == None: # 右孩子不存在
            j = left
        else:
            j = left if self.data[left] < self.data[right] else right
        if self.data[i] > self.data[j]: # 需要下调交换
            self.data[i], self.data[j] = self.data[j], self.data[i]
            self.SiftDown(j)
        else:
            return

    # 算法6-3: 二叉堆的插入操作 Insert(h, x)
    def Insert(self, x):
        if self.size >= self.capacity:
            print("错误：堆已满，无法插入。")
            return

        self.data[self.size+1] = x
        self.size += 1

        for i in range(self.size, 1, -1):
            self.SiftUp(i)

    # 算法6-4: 二叉堆的删顶操作 ExtractMin(h)
    def ExtractMin(self):
        if self.size <= 0:
            print("错误：堆已空，无法删除。")
            return
        top = self.data[1]
        self.data[1] = self.data[self.size]
        self.size -= 1
        self.SiftDown(1)
        return top

if __name__ == '__main__':
    capacity = int(input())
    h = BinaryHeapNode(capacity)
    heapDataList = [int(i) for i in input().split()]
    h.size = len(heapDataList)
    for i in range(1, h.size+1):
        h.data[i] = heapDataList[i-1]
    x = int(input())
    h.Insert(x)
    print("min = "+str(h.ExtractMin()))
    for i in range(1,h.size+1):
        print(h.data[i],end=" ")