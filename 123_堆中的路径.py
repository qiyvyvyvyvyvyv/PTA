"""
将一系列给定数字插入一个初始为空的最小堆h。随后对任意给定的下标i，打印从第i个结点到根结点的路径
"""
class MinHeap():
    def __init__(self, capacity) -> None:
        self.data = []   # 数据元素数组
        self.size = 0    # 规模
        self.capacity = capacity # 容量
        for i in range(capacity+1): # 位置0不使用
            self.data.append(None)

def SiftUp(heap, i):
    elem = heap.data[i]
    while i > 1 and elem < heap.data[i//2]: # 当前结点小于其父结点
        heap.data[i] = heap.data[i//2]
        i //= 2
    heap.data[i] = elem

def SiftDown(heap, i):
    last = heap.size  # 最后一个元素的位置
    elem = heap.data[i]
    while True:
        child = i*2 # child当前是i的左孩子的位置
        if child < last and heap.data[child+1] < heap.data[child]: # 如果i有右孩子并且右孩子更小
            child += 1  # child更新为i的右孩子的位置
        elif child > last: # 如果i是叶子结点
            break    # 已经调整到底，跳出循环
        if heap.data[child] < elem: # 若较小的孩子比elem小
            heap.data[i] = heap.data[child] # 将较小的孩子结点上移
            i = child  # i指向原结点的孩子结点，即向下调整
        else: # 若所有孩子都不比elem小
            break  # 则找到了elem的最终位置，跳出循环
    heap.data[i] = elem

def Insert(heap, x):
    if heap.size == heap.capacity: # 堆已满
        print("错误：堆已满，无法插入。")
    else:
        heap.size += 1
        last = heap.size
        heap.data[last] = x # 暂时将x放入最后一个元素的位置
        SiftUp(heap, last)

def ExtractMin(heap):
    minKey = heap.data[1] # 这是将要返回的最小元
    last = heap.size      # 这是删除前最后一个元素的位置
    heap.size -= 1
    heap.data[1] = heap.data[last] # 暂时将删除前最后一个元素放入根的位置
    SiftDown(heap, 1)      # 从根结点下调
    return minKey

def Solve(n, m):
    heap = MinHeap(n)
    a_list = [int(i) for i in input().split()]
    for i in range(n):
        Insert(heap, a_list[i])
    a_list = [int(i) for i in input().split()]
    for i in range(m):
        print_list = []
        j = a_list[i]
        while j > 0:
            print_list.append(heap.data[j])
            j //= 2
        print(" ".join(map(str, print_list)))

def main():
    n, m = map(int, input().split())
    Solve(n, m)
main()