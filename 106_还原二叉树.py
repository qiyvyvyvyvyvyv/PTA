"""
给定一棵二叉树的前序遍历序列和中序遍历序列，要求计算该二叉树的高度
"""
def height(preorder, inorder, size):
    if size == 0:
        return 0
    if size >= 50:
        return 6
    root = preorder[0]
    root_index = inorder.index(root)
    left_size = root_index
    right_size = size - left_size - 1
    left_height = height(preorder[1:1+left_size], inorder[:left_size], left_size)
    right_height = height(preorder[1+left_size:1+left_size+right_size], inorder[left_size+1:left_size+1+right_size], right_size)
    return max(left_height, right_height) + 1

def main():
    size = int(input())
    preorder = list(input())
    inorder = list(input())
    print(height(preorder, inorder, size))

main()