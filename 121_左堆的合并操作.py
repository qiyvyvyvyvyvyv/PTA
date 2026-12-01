"""
给定左堆类，本题要求实现左堆合并操作的函数。
"""
class LeftistHeapNode():
    def __init__(self, key) -> None:
        self.key = key      # 数据元素
        self.npl  = 1       # 左堆的npl值
        self.left = None    # 左子树
        self.right = None   # 右子树

    def visit(self):
        print(f"{self.key}:{self.npl}")

# 算法6-9 左堆的合并操作 LeftistMerge(h1, h2)
def LeftistMerge(h1, h2):
    if h1 == None and h2 == None:
        return None
    if h2 == None and h1 != None:
        return h1
    if h1 == None and h2 != None:
        return h2
    if h1.key > h2.key:
        h1 = LeftistMerge(h2, h1)
    else:
        if h1.right == None:
            h1.right = h2
        else:
            h1.right = LeftistMerge(h1.right, h2)
    right_npl = h1.right.npl if h1.right != None else 0
    left_npl = h1.left.npl if h1.left != None else 0
    if right_npl > left_npl:
        h1.left, h1.right = h1.right, h1.left
    h1.npl = min(right_npl, left_npl) + 1
    return h1

# 创建堆
def CreateHeap():
    keyList = [int(i) for i in input().split()]
    h1 = None
    for i in range(len(keyList)):
        h2 = LeftistHeapNode(keyList[i])
        h1 = LeftistMerge(h1, h2)
    return h1

# 前序遍历
def PreOrder(tree):
    if tree != None:
        tree.visit()
        PreOrder(tree.left)
        PreOrder(tree.right)

# 中序遍历
def InOrder(tree):
    if tree != None:
        InOrder(tree.left)
        tree.visit()
        InOrder(tree.right)

if __name__ == '__main__':
    h1 = CreateHeap()
    h2 = CreateHeap()
    h1 = LeftistMerge(h1, h2)
    #if h1 : display(h1)
    PreOrder(h1)
    print()
    InOrder(h1)