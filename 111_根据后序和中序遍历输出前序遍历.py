"""
本题要求根据给定的一棵二叉树的后序遍历和中序遍历结果，输出该树的前序遍历结果
"""
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

def main():
    n = int(input())
    inorder = list(input().split())
    postorder = list(input().split())
    root = buildTree(inorder, postorder)
    print("Preorder: ", end='')
    a_list = []
    PreOrder(root, a_list)
    for i in range(len(a_list)):
        if i == len(a_list) - 1:
            print(a_list[i], end='')
        else:
            print(a_list[i], end=' ')

def PreOrder(root, list):
    if root:
        list.append(root.val)
        PreOrder(root.left, list)
        PreOrder(root.right, list)
    return list

def buildTree(inorder, postorder):
    if not inorder or not postorder:
        return None
    root = TreeNode(inorder[-1])
    idx = postorder.index(root.val)
    left_length = idx
    right_length = len(inorder) - left_length - 1
    root.left = buildTree(inorder[:left_length], postorder[:left_length])
    root.right = buildTree(inorder[left_length:right_length + left_length], postorder[left_length + 1:])
    return root

main()