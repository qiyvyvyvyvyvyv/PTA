"""
给定斜堆类，本题要求实现斜堆合并操作的函数
"""
class SkewHeapNode():
    def __init__(self, key) -> None:
        self.key = key      # 数据元素
        self.left = None    # 左子树
        self.right = None   # 右子树

    def visit(self):
        print(self.key, end=" ")

# 算法6-10: 斜堆的合并操作 SkewMerge(h1, h2)
def SkewMerge(h1, h2):
    if h1 == None and h2 == None:
        return None
    if h2 == None and h1 != None:
        return h1
    if h1 == None and h2 != None:
        return h2
    if h1.key > h2.key:
        h1 = SkewMerge(h2, h1)
    else:
        if h1.right == None:
            h1.right = h2
        else:
            h1.right = SkewMerge(h1.right, h2)
        h1.left, h1.right = h1.right, h1.left
    return h1

# 创建斜堆
def CreateHeap():
    keyList = [int(i) for i in input().split()]
    h1 = None
    for i in range(len(keyList)):
        h2 = SkewHeapNode(keyList[i])
        h1 = SkewMerge(h1, h2)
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

if __name__ =='__main__':
    h1 = CreateHeap()
    h2 = CreateHeap()
    h1 = SkewMerge(h1, h2)
    #if h1 : display(h1)
    PreOrder(h1)
    print()
    InOrder(h1)