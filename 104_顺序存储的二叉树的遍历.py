"""
对顺序存储方式存放的二叉树，给出前序、中序和后序遍历的非递归算法实现
"""
class BinaryTreeNode:
    def __init__(self,data=None,size=0):
        self.data = data #数据元素顺序表
        self.size = size #顺序表长度

def main():
    size = int(input())
    data = list(input())
    tree = BinaryTreeNode(data[:size],size)
    stack = [0]
    while stack:
        c = stack.pop()
        print(data[c], end='')
        left = 2 * c + 1
        right = 2 * c + 2
        if right < size and data[right] != '-':
            stack.append(right)
        if left < size and data[left] != '-':
            stack.append(left)

    print()

    stack = [0]
    while stack:
        c = stack.pop()
        left = 2 * c + 1
        right = 2 * c + 2
        if left < size and data[left] != '-':
            stack.append(c)
            stack.append(left)
            continue
        if right < size and data[right] != '-':
            stack.append(right)
        print(data[c], end='')
        data[c] = '-'

    print()

    data = tree.data
    stack = [0]
    while stack:
        c = stack.pop()
        left = 2 * c + 1
        right = 2 * c + 2
        if left < size and data[left] != '-':
            stack.append(c)
            stack.append(left)
            continue
        if right < size and data[right] != '-':
            stack.append(c)
            stack.append(right)
            continue
        print(data[c], end='')
        data[c] = '-'

main()