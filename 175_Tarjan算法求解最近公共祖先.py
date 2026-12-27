"""
给定不相交集结点类和前面实现的方法、二叉树类、节点对类和查询类，本题要求实现查询类使用 Tarjan算法求解最近公共祖先的对应函数。
"""
kMaxSize = 1001

class BinaryTreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def PreOrderDeSerialize(preorder, k, n):
    tree = None
    if k < n:
        data = preorder[k]
        if data != '#':
            tree = BinaryTreeNode(int(data))
            k += 1
            tree.left, k = PreOrderDeSerialize(preorder, k, n)
            k += 1
            tree.right, k = PreOrderDeSerialize(preorder, k, n)
    return tree, k

def BuildTree():
    s = input().split()
    k = 0
    tree, k = PreOrderDeSerialize(s, k, len(s))
    return tree

def printTree(tree):
    if tree != None:
        print(tree.data, end=' ')
        printTree(tree.left)
        printTree(tree.right)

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

class PairNode:
    def __init__(self, u, v):  # 待查询的一对结点(u,v)
        self.u = u
        self.v = v
        self.lca = None  # 记录LCA(u,v)

class QueryNode:
    def __init__(self, size):
        self.nodes = []  # 待查询的结点对列表
        self.size = size  # 查询数量，即数组长度

def LCA(P, u, Set, ancestor, visited):
    visited[u.data] = True
    ancestor[Find(Set, u.data)] = u.data

    for child in (u.left, u.right):
        if child is not None:
            P, Set, ancestor, visited = LCA(P, child, Set, ancestor, visited)

            # 把 child 所在的集合合并到 u 中
            Union(Set, u.data, child.data)

            # 合并后，整个集合的“代表祖先”是 u
            ancestor[Find(Set, u.data)] = u.data

    # 检查所有查询
    for pair in P.nodes:
        if pair.u == u.data and visited[pair.v]:
            pair.lca = ancestor[Find(Set, pair.v)]
        elif pair.v == u.data and visited[pair.u]:
            pair.lca = ancestor[Find(Set, pair.u)]

    return P, Set, ancestor, visited

def LeastCommonAncestor(tree, P):
    root = tree
    Set = InitSet(kMaxSize)
    ancestor = [0] * (kMaxSize + 1)  # 假设集合元素下标从1开始
    visited = [False] * (kMaxSize + 1)  # 假设集合元素下标从1开始

    P, Set, ancestor, visited = LCA(P, root, Set, ancestor, visited)
    return P

def main():
    tree = BuildTree()  # 创建二叉树
    # printTree(tree)
    m = int(input())
    P = QueryNode(m)  # 创建查询集

    for i in range(m):  # 读入待查询的结点对，并初始化其LCA为空
        u, v = map(int, input().split())
        P.nodes.append(PairNode(u, v))

    P = LeastCommonAncestor(tree, P)  # 求查询集P中所有结点对的LCA

    for i in range(m):
        print(f"LCA({P.nodes[i].u}, {P.nodes[i].v}) = {P.nodes[i].lca}")


main()
