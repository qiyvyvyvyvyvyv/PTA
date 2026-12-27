"""
给定不相交集结点类和上题要求实现的初始化及合并方法，本题要求实现不相交集以路径压缩策略查找元素所在的集合的对应函数。
"""
kMaxSize = 1000  # 集合最大元素个数

# 算法9-4：初始化采用按秩合并策略的不相交集 InitSet(set, n)
class SetNode:
    def __init__(self, parent=-1, rank=0):
        self.parent = parent
        self.rank = rank

def InitSet(n):
    Set = [SetNode() for _ in range(kMaxSize + 1)]  # 创建 kMaxSize + 1 个 SetNode 对象的列表
    for i in range(1, n + 1):
        Set[i] = SetNode(i)  # 假设集合元素下标从1开始
    return Set

# 算法9-5：合并两个元素所在的集合 Union(set, x, y)
def Union(Set, x, y):
    i = Find(Set, x)
    j = Find(Set, y)
    if i != j:
        if Set[i].rank < Set[j].rank:
            Set[i].parent = j
        elif Set[i].rank > Set[j].rank:
            Set[j].parent = i
        else:
            Set[i].parent = j
            Set[j].rank += 1

# 算法9-6：以路径压缩策略查找元素所在的集合 Find(Set, x)
def Find(Set, x):
    if Set[x].parent != x:
        Set[x].parent = Set[Set[x].parent].parent
        x = Set[x].parent
    return Set[x].parent

def main():
    n, m = map(int, input().split())

    Set = InitSet(n)
    for _ in range(m):
        x, y = map(int, input().split())
        if Find(Set, x) != Find(Set, y):
            Union(Set, x, y)

    m = int(input())
    for _ in range(m):
        x, y = map(int, input().split())
        if Find(Set, x) == Find(Set, y):
            print("yes")
        else:
            print("no")

    for i in range(1, n + 1):
        print(f"set[{i}].parent = {Set[i].parent}, rank = {Set[i].rank}")


main()