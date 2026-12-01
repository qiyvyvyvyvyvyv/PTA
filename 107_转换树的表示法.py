"""
父亲表示法是树最简单、空间效率最高的存储结构。
请设计将基于父亲表示法的树转换为孩子兄弟表示法，即二叉链表结构的树的算法。
在此规定任一结点的子结点按索引编号的递增序从头向尾链接
"""
class BinaryTree:  # 孩子兄弟表示法
    def __init__(self, data, first_child=None, next_sibling=None):
        self.data = data
        self.first_child = first_child
        self.next_sibling = next_sibling

class TreeNode:  # 父亲表示法
    def __init__(self, data, parent=-1):
        self.data = data
        self.parent = parent

def NewTreeNode(data):
    # 创建数据为data的单根树
    node_ptr = BinaryTree(data)
    return node_ptr

def PreOrder(tree):
    if tree is None:  # 空
        return None
    else:
        print(tree.data)
        PreOrder(tree.first_child)
        PreOrder(tree.next_sibling)

def ConvertTree(tree, n):
    if n == 0:
        return None
    father_child_tree = None
    idx = 0
    for i in range(n):
        if tree[i].parent == -1:
            father_child_tree = NewTreeNode(tree[i].data)
            idx = i
            break
    CreateFatherChildTree(father_child_tree, tree, idx, n)
    return father_child_tree

def CreateFatherChildTree(father_child_tree, tree, idx, n):
    for i in range(n):
        if tree[i].parent == idx:
            father_child_tree.first_child = NewTreeNode(tree[i].data)
            CreateFatherChildTree(father_child_tree.first_child, tree, i, n)
            break
    parent_idx = tree[idx].parent
    for i in range(n):
        if tree[i].parent == parent_idx and i > idx:
            father_child_tree.next_sibling = NewTreeNode(tree[i].data)
            CreateFatherChildTree(father_child_tree.next_sibling, tree, i, n)
            break

def main():
    n = int(input())
    tree = []
    for _ in range(n):
        data, parent = map(int, input().split())
        tree.append(TreeNode(data, parent))
    root = ConvertTree(tree, n)
    PreOrder(root)


main()