"""
二叉树的宽度是指各层结点数的最大值。本题就要求根据层序序列计算给定二叉树的宽度
"""
from collections import deque
class BinaryTreeNode:
    def __init__(self, value=0, left_tree=None, right_tree=None) -> None:
        self.data = value  # 数据元素
        self.left = left_tree  # 左子树指针
        self.right = right_tree  # 右子树指针

    def visit(self):
        print(self.data, end=" ")

    # 序列化生成二叉树 输入列表 位值为-1则创建空节点

def deserialize(valList):
    def createTreeByLevelTraversal(node, valList):
        queue = deque([node])
        i = 0
        while queue and i < len(valList):
            curNode = queue.popleft()
            i += 1
            if i < len(valList):
                nextVal = valList[i]
                if nextVal != -1:
                    leftNode = BinaryTreeNode(nextVal)
                    curNode.left = leftNode
                    queue.append(leftNode)
            i += 1
            if i < len(valList):
                nextVal = valList[i]
                if nextVal != -1:
                    rightNode = BinaryTreeNode(nextVal)
                    curNode.right = rightNode
                    queue.append(rightNode)

    for i in reversed(range(len(valList))):  # 去掉多余的null
        if valList[i] == -1:
            valList.pop()
        else:
            break
    length = len(valList)
    if length == 0:  # 若为空，直接返回None
        return None
    root = BinaryTreeNode(int(valList[0]))
    # 调用创建函数
    createTreeByLevelTraversal(root, valList)
    return root

def Width(levelOrder, n):
    a = list(levelOrder)
    if not a or a[0] == -1:  # 空树
        return 0
    q = deque([a[0]])
    i = 0
    width = 0
    while q:
        width = max(width, len(q))
        for _ in range(len(q)):
            q.popleft()
            for _ in range(2):
                i += 1
                if i < len(a) and a[i] != -1:
                    q.append(a[i])
    return width
    # maxWidth = 0
    # count = 0
    # i, level = 0, 0
    # while i < n:
    #     count = 2 ** level
    #     level_width = 0
    #     for j in range(count):
    #         if i < n and levelOrder[i] != -1:
    #             level_width += 1
    #         i += 1
    #     maxWidth = max(maxWidth, level_width)
    #     level += 1
    # return maxWidth

def main():
    n = int(input())
    treeData = list(map(int, input().split()))
    print(Width(treeData, n))

main()