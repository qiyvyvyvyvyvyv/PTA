"""
设顺序存储的二叉树中有编号为i和j的两个结点，请设计算法求出它们最近的公共祖先结点的编号和值
"""
def lowest_common_ancestor(n, tree, i, j):
    if i + 1 > n or tree[i] == 0:
        print(f"ERROR: T[{i + 1}] is NULL")
        return
    if j + 1 > n or tree[j] == 0:
        print(f"ERROR: T[{j + 1}] is NULL")
        return
    while i != j:
        if i > j:
            i = (i - 1) // 2
        else:
            j = (j - 1) // 2
    if tree[i] == 0:
        print(f"ERROR: T[{i + 1}] is NULL")
        return
    else:
        print(i + 1, tree[i])
        return

def main():
    n = int(input())
    tree = list(map(int, input().split()))
    i, j = map(int, input().split())
    lowest_common_ancestor(n, tree, i - 1, j - 1)

main()