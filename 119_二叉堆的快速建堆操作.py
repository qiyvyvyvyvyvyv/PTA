"""
给定二叉堆类和对应的下调函数，本题要求实现二叉堆快速建堆操作的对应函数
"""
class BinaryHeapNode():
    def __init__(self, capacity) -> None:
        self.data = []   # 数据元素数组
        self.size = 0    # 规模
        self.capacity = capacity # 容量
        for i in range(capacity+1): # 位置0不使用
            self.data.append(None)

    def SiftDown(self, i):
        last = self.size  # 最后一个元素的位置
        elem = self.data[i]
        while True:
            child = i*2 # child当前是i的左孩子的位置
            if child < last and self.data[child+1] < self.data[child]: # 如果i有右孩子并且右孩子更小
                child += 1  # child更新为i的右孩子的位置
            elif child > last: # 如果i是叶子结点
                break    # 已经调整到底，跳出循环
            if self.data[child] < elem: # 若较小的孩子比elem小
                self.data[i] = self.data[child] # 将较小的孩子结点上移
                i = child  # i指向原结点的孩子结点，即向下调整
            else: # 若所有孩子都不比elem小
                break  # 则找到了elem的最终位置，跳出循环
        self.data[i] = elem

    # 算法6-6: 二叉堆的快速建堆操作 MakeHeapDown(h)
    def MakeHeapDown(self):
        for i in range(self.size//2, 0, -1):
            self.SiftDown(i)

#  以 list 中所有元素创建一个优先级队列 pq
def MakePQueue(h, list):
    for i in range(len(list)):
        h.data[i+1] = list[i] # 复制list到堆中
    h.size = len(list)
    h.MakeHeapDown() # 快速建堆

if __name__ == '__main__':
    capacity = int(input())
    h = BinaryHeapNode(capacity)
    list = [int(i) for i in input().split()]
    MakePQueue(h, list)
    for i in range(1,h.size+1):
        print(h.data[i],end=" ")