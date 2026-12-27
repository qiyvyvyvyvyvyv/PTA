"""
某公司有多个仓库，每个仓库中存放着一定数量的积压物资。为了降低存储成本和后续处理压力，公司计划进行 k 次物资处理操作。
在每次操作中，可以选择任意一个仓库，将该仓库的物资数量削减为原来的一半（消减物质数量向下取整，即移除原数量的一半左右）。
目标是经过 k 次操作后，使所有仓库中剩余的物资总数量达到最小值。
输入输出说明:
l 输入格式：
第一行: 两个整数 n 和 k，分别代表仓库的数量和操作次数。
第二行: n 个整数，代表每个仓库中初始的物资数量。
l 输出格式：
输出一个整数，代表 k 次操作后，所有仓库中剩余物资总数量的最小值。
"""
def main():
    n, k = map(int, input().split())
    warehouses = list(map(int, input().split()))
    heap = MinHeap(n)
    for w in warehouses:
        heap.Insert(w)
    for i in range(k):
        min_value = heap.ExtractMin()
        min_value = min_value - min_value // 2
        heap.Insert(min_value)
    result = 0
    for i in range(n):
        result += heap.ExtractMin()
    print(result)

class MinHeap:
    def __init__(self, capacity):
        self.capacity = capacity
        self.size = 0
        self.heap = [0] * (capacity + 1)

    def ShiftUp(self, index):
        while index // 2 > 0 and self.heap[index] > self.heap[index // 2]:
            self.heap[index], self.heap[index // 2] = self.heap[index // 2], self.heap[index]
            index //= 2

    def ShiftDown(self, index):
        while 2 * index <= self.size:
            j = 2 * index
            if j + 1 <= self.size and self.heap[j + 1] > self.heap[j]:
                j += 1
            if self.heap[index] >= self.heap[j]:
                break
            self.heap[index], self.heap[j] = self.heap[j], self.heap[index]
            index = j

    def Insert(self, v):
        self.heap[self.size + 1] = v
        self.size += 1
        self.ShiftUp(self.size)

    def ExtractMin(self):
        if self.size == 0:
            return None
        min_value = self.heap[1]
        self.heap[1] = self.heap[self.size]
        self.size -= 1
        self.ShiftDown(1)
        return min_value

if __name__ == "__main__":
    main()