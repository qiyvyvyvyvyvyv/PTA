"""
请根据给定的n个权重，建立哈夫曼树，并计算带权路径长度WPL
"""
# 6-12 哈夫曼树的实现
# 哈夫曼树的定义
class HuffmanTree:
    def __init__(self, weight, left=None, right=None):
        self.weight = weight  # 权重
        self.left = left  # 左孩子指针
        self.right = right  # 右孩子指针

# 单根树集合的定义
kMaxSize = 10000
NIL = -1

class List:
    def __init__(self):
        self.data = [None] * kMaxSize  # 存储数据的数组
        self.last = -1  # 线性表中最后一个元素在数组中的位置

def InitList(list):
    list.data = [None] * kMaxSize
    list.last = -1

def Length(list):
    return list.last + 1

# 树的集合的定义
class MinHeap:
    def __init__(self, capacity):
        self.data = [None] * capacity  # 数据元素数组
        self.size = 0  # 规模
        self.capacity = capacity  # 容量

def SiftUp(h, i):
    elem = h.data[i]
    while i > 0 and elem.weight < h.data[(i - 1) // 2].weight:  # 比父亲权重小，则交换
        h.data[i] = h.data[(i - 1) // 2]
        i = (i - 1) // 2
    h.data[i] = elem

def SiftDown(h, i):
    last = h.size
    elem = h.data[i]
    while True:
        child = 2 * i + 1  # 左孩子
        if child < last and h.data[child + 1].weight < h.data[child].weight:  # 如果有右孩子且右孩子比左孩子权重小
            child += 1
        if child >= last or elem.weight <= h.data[child].weight:  # 没有孩子或者孩子比父亲权重大
            break
        h.data[i] = h.data[child]
        i = child
    h.data[i] = elem

def Insert(h, x):
    h.data[h.size] = x  # x放到最后
    SiftUp(h, h.size)
    h.size += 1  # 树结点增1

def ExtractMin(h):
    min_elem = h.data[0]  # 根是最小权重结点
    h.size -= 1
    h.data[0] = h.data[h.size]  # 最后1个数据复制到根
    SiftDown(h, 0)  # 下移调整堆
    return min_elem

def InitPQueue(pq, capacity):
    pq.data = [None] * capacity
    pq.size = 0
    pq.capacity = capacity

def MakePQueue(pq, list):
    for i in range(Length(list)):
        Insert(pq, list.data[i])

def NewNode(weight):
    return HuffmanTree(weight)

def CreateHuffmanTree(w):
    pq = MinHeap(kMaxSize)
    MakePQueue(pq, w)
    while pq.size > 1:
        left = ExtractMin(pq)
        right = ExtractMin(pq)
        parent = NewNode(left.weight + right.weight)
        parent.left = left
        parent.right = right
        Insert(pq, parent)
    return pq

def WPL(tree, depth):
    weight = 0
    if depth == 0:
        tree = tree.data[0]
    if tree.left == None and tree.right == None:
        weight += tree.weight * depth
    else:
        weight += WPL(tree.left, depth + 1)
        weight += WPL(tree.right, depth + 1)
    return weight

def main():
    n = int(input())
    nodes = List()
    InitList(nodes)
    for _ in range(n):
        w = int(input())
        nodes.data[nodes.last + 1] = NewNode(w)
        nodes.last += 1

    tree = CreateHuffmanTree(nodes)
    print(WPL(tree, 0))


main()