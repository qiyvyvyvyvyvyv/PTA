"""
农夫要修理牧场的一段栅栏，他测量了栅栏，发现需要n块木头，每块木头长度为整数li个长度单位，于是他购买了一条很长的、能锯成n块的木头，
即该木头的长度是li的总和。
但是农夫自己没有锯子，请人锯木的酬金跟这段木头的长度成正比。为简单起见，
不妨就设酬金等于所锯木头的长度。例如，要将长度为20的木头锯成长度为8、7和5的三段，
第一次锯木头花费20，将木头锯成12和8；第二次锯木头花费12，将长度为12的木头锯成7和5，
总花费为32。如果第一次将木头锯成15和5，则第二次锯木头花费15，总花费为35（大于32）。
请编写程序帮助农夫计算将木头锯成n块的最少花费
"""
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None
#
#     def __lt__(self, other):
#         return self.val < other.val
#
# def CreateHaFuManTree(n, l):
#     if n == 0:
#         return None
#     if n == 1:
#         return TreeNode(l[0])
#     nodes = [TreeNode(x) for x in l]
#     while len(nodes) > 1:
#         nodes.sort()
#         left = nodes.pop(0)
#         right = nodes.pop(0)
#         node = TreeNode(left.val + right.val)
#         node.left = left
#         node.right = right
#         nodes.append(node)
#     return nodes[0]
#
# def CalculateCost(tree, weight=0):
#      if tree is None:
#         return 0
#      if tree.left is None and tree.right is None:
#          return weight * tree.val
#      else:
#          return CalculateCost(tree.left, weight + 1) + CalculateCost(tree.right, weight + 1)
import heapq
class BinaryTreeNode:
    def __init__(self, weight, left=None, right=None):
        self.weight = weight
        self.left = left
        self.right = right

    def __lt__(self, other):  # 用于类对象的比较
        return self.weight < other.weight

def CreateBinaryTree(value, left_tree=None, right_tree=None):
    tree = BinaryTreeNode(value, left_tree, right_tree)
    return tree

def CreateHuffmanTree(w):
    if not w:
        return CreateBinaryTree(0)
    heap = [CreateBinaryTree(x) for x in w]
    heapq.heapify(heap)
    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        heapq.heappush(heap, CreateBinaryTree(left.weight + right.weight, left, right))
    return heap[0]

def WPL(tree, depth):  # 根据Huffman树计算编码总长度
    if tree.left == None:  # 是叶子结点
        return (depth * tree.weight)
    else:  # 否则一定有2个孩子
        return (WPL(tree.left, depth + 1) + WPL(tree.right, depth + 1))

def main():
    n = int(input())
    l = list(map(int, input().split()))
    tree = CreateHuffmanTree(l)
    print(WPL(tree, 0))

main()