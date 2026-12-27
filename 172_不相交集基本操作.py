"""
本题要求实现不想交集基本操作（包括初始化、查找、合并）的对应函数。
"""
kMaxSize = 1000

# 算法9-1：初始化不相交集 InitSet(set, n)
def InitSet(n):
    Set = [i for i in range(n + 1)]
    return Set

# 算法9-2：查找元素所在的集合 Find(set, x)
def Find(set, x):
    while set[x] != x:
        x = set[x]
    return x

# 算法9-3：合并两个元素所在的集合 Union(set, x, y)
def Union(set, x, y):
    x = Find(set, x)
    y = Find(set, y)
    if x != y:
        set[x] = y

def main():
    n, m = map(int, input().split())

    Set = InitSet(n)
    for _ in range(m):
        x, y = map(int, input().split())
        if Find(Set, x) != Find(Set, y):
            # Set = Union(Set, x, y)
            Union(Set, x, y)

    for i in range(1, n + 1):
        print(f"set[{i}] = {Set[i]}")

    m = int(input())
    for _ in range(m):
        x, y = map(int, input().split())
        if Find(Set, x) == Find(Set, y):
            print("yes")
        else:
            print("no")


main()