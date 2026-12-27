"""
给定不相交集结点类，本题要求实现不相交集按轶合并的对应函数
"""
kMaxSize = 1000  # 集合最大元素个数

class SetNode:
    def __init__(self, parent=-1, rank=0):
        self.parent = parent
        self.rank = rank

# 算法9-4：初始化采用按秩合并策略的不相交集 InitSet(n)
def InitSet(n):
    Set = [SetNode(i) for i in range(n + 1)]
    return Set

def Find(Set, x):
    while x != Set[x].parent:
        x = Set[x].parent
    return x

# 算法9-5：合并两个元素所在的集合 Union(set, x, y)
def Union(Set, x, y):
    x_root = Find(Set, x)
    y_root = Find(Set, y)
    if x_root == y_root:
        return
    if Set[x_root].rank > Set[y_root].rank:
        Set[y_root].parent = x_root
    else:
        Set[x_root].parent = y_root
        if Set[x_root].rank == Set[y_root].rank:
            Set[y_root].rank += 1

def main():
    n, m = map(int, input().split())

    Set = InitSet(n)
    for _ in range(m):
        x, y = map(int, input().split())
        if Find(Set, x) != Find(Set, y):
            Union(Set, x, y)

    for i in range(1, n + 1):
        print(f"set[{i}].parent = {Set[i].parent}, rank = {Set[i].rank}")

    m = int(input())
    for _ in range(m):
        x, y = map(int, input().split())
        if Find(Set, x) == Find(Set, y):
            print("yes")
        else:
            print("no")

main()
