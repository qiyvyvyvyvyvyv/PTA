"""
某电商平台需要对商品的日销量数据进行实时监控，当销量排名靠前的商品库存不足时，需触发补货预警。
系统的核心需求是：从当日所有商品的销量数据中，快速找到第 k 个最大的销量值，
以此作为库存预警的阈值 —— 所有销量大于等于该阈值的商品（即排名前 k 的商品）将被标记为 "重点关注商品"，优先安排补货。
请你编写一个程序，根据给定的商品销量数组和目标序数 k，计算并返回该第 k 个最大的销量值。
注意：
销量值为非负整数（范围为 0 到 10^9），
且可能存在多个商品销量相同的情况（例如多件商品销量均为 500），
此时排名按实际排序位置计算，如销量数组[1000,800,800,600]中，k=2 时第 2 个最大的销量值为 800。
本题中的 "第 k 个最大" 指数组按从大到小排序后，位于第 k 个位置的元素（排序后索引从 1 开始）。
输入输出说明:
输入格式：
第一行包含两个整数 N 和 k，分别代表当日监控的商品总数（N≥1）和预警阈值对应的排名 k（1≤k≤N）。
第二行包含 N 个整数，代表所有商品的当日销量，每个销量为 0 到 10^9之间的整数。
输出格式：
输出一个整数，代表数组中第 k 个最大的元素
"""
class MinHeap():
    def __init__(self) -> None:
        self.data = []   # 数据元素数组
        self.size = 0    # 规模
        self.capacity = 1000000 # 容量

def SiftDown(heap, i):
    elem = heap.data[i]
    while True:
        child = i*2
        if child > heap.size:
            break
        if child + 1 <= heap.size and heap.data[child+1] > heap.data[child]:
            child += 1
        if heap.data[child] > elem:
            heap.data[i] = heap.data[child]
            i = child
        else:
            break
    heap.data[i] = elem

def MakeHeapDown(a_list) -> MinHeap:
    heap = MinHeap()
    heap.data = [0] + a_list
    heap.size = len(a_list)
    for i in range(heap.size//2, 0, -1):
        SiftDown(heap, i)
    return heap

def ExtractMin(heap):
    minKey = heap.data[1]
    heap.data[1] = heap.data[heap.size]
    heap.size -= 1
    SiftDown(heap, 1)
    return minKey

def main():
    n, k = map(int, input().split())
    a_list = [int(i) for i in input().split()]
    heap = MakeHeapDown(a_list)
    for i in range(k-1):
        ExtractMin(heap)
    print(heap.data[1])

if __name__ == "__main__":
    main()