"""
给定一个完全二叉树的层序遍历序列，请判断该二叉树是否是二叉堆
arr为完全二叉树的层序遍历序列，对每个输入中给定的二叉树，如果其对应了一个最大堆，则在一行中输出“Max Heap”；
如果对应最小堆，则输出“Min Heap”；否则输出“Not Heap”。随后在下一行输出这棵树的后序遍历序列。序列输出用空格分隔。
"""
def is_heap(arr):
    is_max = True
    is_min = True
    n = len(arr)

    for i in range(n):
        child = 2 * i + 1
        if child < n:
            if arr[child] > arr[i]:
                is_max = False
            if arr[child] < arr[i]:
                is_min = False
        if child + 1 < n:
            if arr[child + 1] > arr[i]:
                is_max = False
            if arr[child + 1] < arr[i]:
                is_min = False
    if is_max:
        print("Max Heap")
    elif is_min:
        print("Min Heap")
    else:
        print("Not Heap")
    result = []
    postorder(arr, 0, result)
    print(' '.join(map(str, result)))

def postorder(arr, i, result):
    if i >= len(arr):
        return
    postorder(arr, 2 * i + 1, result)
    postorder(arr, 2 * i + 2, result)
    result.append(arr[i])

if __name__ == '__main__':
    m, n = [int(i) for i in input().split()[:2]]
    for _ in range(m):
        data = [int(i) for i in input().split()]
        is_heap(data)
