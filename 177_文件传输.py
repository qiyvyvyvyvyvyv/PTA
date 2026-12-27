"""
当两台计算机双向连通的时候，文件是可以在两台机器间传输的。给定一套计算机网络，请你判断任意两台指定的计算机之间能否传输文件？
"""
kMaxSize = 10000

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
    if x != Set[x].parent:
        Set[x].parent = Find(Set, Set[x].parent)
    return Set[x].parent

# 处理I操作，将两台机器连通
def InputConnection(Set, c1, c2):
    Union(Set, c1, c2)

# 处理C操作，判断两台机器是否连通
def CheckConnection(Set, c1, c2):
    if Find(Set, c1) == Find(Set, c2):
        print("yes")
    else:
        print("no")

# 处理S操作，检查有多少个根结点
def CheckNetwork(Set, n):
    count = 0

    for i in range(1, n + 1):
        if Find(Set, i) == i:
            count += 1

    if count == 1:
        print("The network is connected.")
    else:
        print(f"There are {count} components.")

def main():
    n = int(input())
    Set = InitSet(n)

    cmd = ''
    while cmd != 'S':
        cmd = input().split()
        if len(cmd) == 3:
            cmd, c1, c2 = cmd[0], int(cmd[1]), int(cmd[2])
        else:
            cmd = cmd[0]
        if cmd == 'I':
            InputConnection(Set, int(c1), int(c2))
        elif cmd == 'C':
            CheckConnection(Set, int(c1), int(c2))
        elif cmd == 'S':
            CheckNetwork(Set, n)

main()
