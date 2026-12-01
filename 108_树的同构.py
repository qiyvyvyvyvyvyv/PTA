"""
给定两棵树T1和T2。如果T1可以通过若干次左右孩子互换就变成T2，
则我们称两棵树是“同构”的。例如图5-2给出的两棵树就是同构的，
因为我们把其中一棵树的结点A、B、G的左右孩子互换后，就得到另外一棵树
"""
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

def isomorphic(T1, T2):
    if T1 is None and T2 is None:
        return True
    if T1 is None or T2 is None:
        return False
    if T1.val != T2.val:
        return False
    que1 = [T1]
    que2 = [T2]
    while que1 and que2:
        node1 = que1.pop(0)
        node2 = que2.pop(0)
        if node1.left and node2.left:
            if node1.left.val != node2.left.val:
                if node2.right and node1.left.val != node2.right.val:
                    return False
                else:
                    left = node2.left
                    node2.left = node2.right
                    node2.right = left
            que1.append(node1.left)
            que2.append(node2.left)
        if node1.right and node2.right:
            if node1.right.val != node2.right.val:
                return False
            que1.append(node1.right)
            que2.append(node2.right)
        if node1.left and not node2.left:
            if node2.right and node1.left.val != node2.right.val:
                return False
            else:
                left = node2.left
                node2.left = node2.right
                node2.right = left
                que1.append(node1.left)
                que2.append(node2.left)
        if node1.right and not node2.right:
            if node2.left and node1.right.val != node2.left.val:
                return False
            else:
                left = node2.left
                node2.left = node2.right
                node2.right = left
                que1.append(node1.right)
                que2.append(node2.right)
        if (not node1.left and not node1.right and node2.left) or (not node1.left and not node1.right and node2.right):
            return False
    return True

def CreateTwoTree(root, a_list, idx=0):
    if root is None:
        root = TreeNode(a_list[idx][0])
    if a_list[idx][1] != '-':
        root.left = TreeNode(a_list[int(a_list[idx][1])][0])
        CreateTwoTree(root.left, a_list, int(a_list[idx][1]))
    if a_list[idx][2] != '-':
        root.right = TreeNode(a_list[int(a_list[idx][2])][0])
        CreateTwoTree(root.right, a_list, int(a_list[idx][2]))
    return root

def CreateTree():
    root = None
    a_list = []
    n = int(input())
    if n == 0:
        return root
    two_list = [False] * n
    for i in range(n):
        data = input().split()
        if data[1] != '-':
            two_list[int(data[1])] = True
        if data[2] != '-':
            two_list[int(data[2])] = True
        a_list.append(data)
    root = CreateTwoTree(root, a_list, two_list.index(False))
    return root

def main():
    tree1 = CreateTree()
    tree2 = CreateTree()
    if isomorphic(tree1, tree2):
        print("Yes")
    else:
        print("No")

main()