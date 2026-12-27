"""
将一系列给定数字顺序插入一个初始为空的最小堆。随后判断一系列相关命题是否为真。命题分下列几种：
x is the root：x是根结点；
x and y are siblings：x和y是兄弟结点；
x is the parent of y：x是y的父结点；
x is a child of y：x是y的一个子结点。
elements为最小堆序列，propositions为命题列表，对输入的每个命题，如果其为真，则在一行中输出T，否则输出F。
"""
def is_proposition_true(elements, propositions):
    heap = MakeHeap(elements)
    for proposition in propositions:
        a_list = proposition.split()
        x = int(a_list[0])
        if a_list[1] == 'is':
            if a_list[3] == 'root':
                print('T' if x == heap.data[1] else 'F')
            else:
                y = int(a_list[len(a_list) - 1])
                if a_list[3] == 'parent':
                    for i in range(1, heap.size + 1):
                        if heap.data[i] == x:
                            print('T' if i * 2 <= heap.size and (heap.data[i * 2] == y or i * 2 + 1 <= heap.size and heap.data[i * 2 + 1] == y) else 'F')
                            break
                else:
                    for i in range(1, heap.size + 1):
                        if heap.data[i] == x:
                            print('T' if i // 2 >= 1 and heap.data[i // 2] == y else 'F')
                            break
        else:
            y = int(a_list[2])
            index_x = 0
            for i in range(1, heap.size + 1):
                if heap.data[i] == x:
                    index_x = i
                    break
            if ((index_x + 1 <= heap.size and heap.data[index_x + 1] == y and index_x // 2 == (index_x + 1) // 2)
                    or (index_x - 1 >= 1 and heap.data[index_x - 1] == y and index_x // 2 == (index_x - 1) // 2)):
                print('T')
            else:
                print('F')

class MinHeap:
    def __init__(self, capacity):
        self.data = [0]
        self.size = 0
        self.capacity = capacity

    def ShiftUp(self, i):
        while i > 1 and self.data[i] < self.data[i // 2]:
            self.data[i], self.data[i // 2] = self.data[i // 2], self.data[i]
            i //= 2

    def Insert(self, v):
        self.data.append(v)
        self.size += 1
        self.ShiftUp(self.size)

def MakeHeap(arr):
    heap = MinHeap(len(arr) + 10)
    for v in arr:
        heap.Insert(v)
    return heap


if __name__ == '__main__':
    n, m = [int(i) for i in input().split()[:2]]
    data = [int(i) for i in input().split()]
    propositions = []
    for _ in range(m):
         propositions.append(input())
    is_proposition_true(data, propositions)