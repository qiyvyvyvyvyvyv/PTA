"""
对于给定的二叉树，本题要求按从上到下、从左到右的顺序输出其所有叶结点。
"""
def main():
    n = int(input())
    if n == 0:
        print("")
        return
    tree_node = []
    has_parents = [False] * n
    for i in range(n):
        root = input().split()
        tree_node.append(root)
        if root[0] != '-':
            has_parents[int(root[0])] = True
        if root[1] != '-':
            has_parents[int(root[1])] = True
    idx = has_parents.index(False)
    tree = [idx]
    a_list = []
    i = 0
    while i < n:
        i += 1
        idx = tree.pop(0)
        if tree_node[idx][0] == '-' and tree_node[idx][1] == '-':
            a_list.append(idx)
        else:
            if tree_node[idx][0] != '-':
                tree.append(int(tree_node[idx][0]))
            if tree_node[idx][1] != '-':
                tree.append(int(tree_node[idx][1]))
    for i in range(len(a_list)):
        if i == len(a_list) - 1:
            print(a_list[i])
        else:
            print(a_list[i], end=' ')

main()