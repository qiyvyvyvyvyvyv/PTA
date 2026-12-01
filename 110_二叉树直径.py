"""
树中两个结点间的路径长度，是指从一个结点沿着树中的边走到另一个结点所经过的最少的边数。
二叉树的直径是指任意两个结点之间路径长度的最大值。请给出计算二叉树直径的算法
"""
class BinaryTreeNode:
    def __init__(self,data,left=None,right=None):
        self.data = data
        self.left = left
        self.right = right

def BuildTree( preorder, inorder,  n):
# 根据前序遍历序列和中序遍历序列构建有n个结点的二叉树
    if n==0:
        tree = None #递归终止条件，空树
    else:
        #建立当前根结点
        tree = BinaryTreeNode(preorder[0])
        # 在中序遍历序列中找根结点
        for i in range(n):
            if inorder[i] == preorder[0]:
                break
        #递归构建左右子树
        tree.left = BuildTree(preorder[1:i+1], inorder[0:i], i)
        tree.right = BuildTree(preorder[i+1:], inorder[i+1:], n-i-1)
    return tree

global best_len

def Diameter(tree):
    if tree is None:
        return 0
    global best_len
    best_len = 0
    que = [tree]
    while que:
        for _ in range(len(que)):
            node = que.pop(0)
            best_len = max(best_len, Height(node.left) + Height(node.right))
            if node.left:
                que.append(node.left)
            if node.right:
                que.append(node.right)
    return best_len

def Height(tree):
    if tree is None:
        return 0
    else:
        return max(Height(tree.left), Height(tree.right)) + 1

def main():
    n = int(input())
    preorder = input()
    inorder = input()
    tree = BuildTree(preorder, inorder, n)
    print(Diameter(tree))

main()