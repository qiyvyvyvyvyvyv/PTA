"""
给定一棵D度完全树的前序遍历序列，请输出该树的层序遍历序列。并且，对任意给定的结点，请输出从该结点到根结点的路径。
正整数n和d，分别是树中结点个数和树的度。
preorder为树的前序遍历序列。
整数k为positions列表的长度，positions是结点的位置的列表，这里结点位置是指该结点在层序遍历中的位序。
要求首先在一行中输出这个D度完全树的层序遍历序列。随后对于每个输入的结点位置，在一行中输出从该结点到根结点的路径。
注意同行数字间以1个空格分隔，行首尾不得有多余空格。
"""
def process_tree_and_queries(n, d, preorder, k, positions):
    level = [0] * n
    ptr = 0

    def build(p):
        nonlocal ptr
        level[p] = preorder[ptr]
        ptr += 1
        for j in range(1, d + 1):
            child = d * p + j
            if child < n:
                build(child)

    build(0)
    print(' '.join(map(str, level)))

    for pos in positions:
        p = pos
        path = []
        while True:
            path.append(level[p])
            if p == 0:
                break
            p = (p - 1) // d
        print(' '.join(map(str, path)))


if __name__ == '__main__':
    n, d = [int(i) for i in input().split()[:2]]
    values = [int(i) for i in input().split()]
    k = int(input())
    positions = [int(i) for i in input().split()]

    # 示例输出
    process_tree_and_queries(n, d, values, k, positions)