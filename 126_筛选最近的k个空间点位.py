"""
在地理信息检索、无人机目标筛选等场景中，常需要从大量空间点位中快速定位距离基准点最近的若干目标。
现给定一个包含 N 个空间点位的列表 points（每个点位用坐标[x,y] 表示），以及需要筛选的目标数量 k。
请从这些点位中，筛选出距离基准点（0, 0）最近的 k 个点位。
注意：距离计算采用欧几里得距离，但为避免浮点数运算带来的精度误差与性能损耗，建议通过比较距离的平方（x²+y²）来判断远近关系。
"""
def dist(p):
    x, y = p
    return x * x + y * y

class MinHeap:
    def __init__(self, capacity):
        self.capacity = capacity
        self.size = 0
        self.heap = []

    def ShiftDown(self, i):
        elem = self.heap[i]
        while 2 * i <= self.size:
            child = 2 * i
            if child + 1 <= self.size and (dist(self.heap[child + 1]), self.heap[child + 1][0]) < (dist(self.heap[child]), self.heap[child][0]):
                child += 1
            if (dist(self.heap[child]), self.heap[child][0]) < (dist(elem), elem[0]):
                self.heap[i] = self.heap[child]
                i = child
            else:
                break
        self.heap[i] = elem

    def ExtractMin(self):
        if self.size == 0:
            return None
        minPoint = self.heap[1]
        self.heap[1] = self.heap[self.size]
        self.size -= 1
        if self.size > 1:
            self.ShiftDown(1)
        return minPoint


def MakeHeap(arr):
    heap = MinHeap(len(arr) + 10)
    heap.heap = [None] + arr
    heap.size = len(arr)
    for i in range(heap.size // 2, 0, -1):
        heap.ShiftDown(i)
    return heap


def main():
    n, m = map(int, input().split())
    a_list = []
    for _ in range(n):
        x, y = map(int, input().split())
        a_list.append((x, y))

    heap = MakeHeap(a_list)
    for _ in range(m):
        x, y = heap.ExtractMin()
        print(x, y)


if __name__ == "__main__":
    main()