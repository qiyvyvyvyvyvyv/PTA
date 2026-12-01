"""
现有一个以二叉树结构表示的物流运输网络，根结点代表仓库，叶子结点代表各终端客户，其余结点代表中转站点。
二叉树中每个结点的值表示从父结点到该结点的运输成本。
给定一个运输预算 targetSum，请找出所有从仓库到终端客户的运输路径，要求这些路径的总运输成本恰好等于该预算
"""
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

def main():
    n = int(input())
    data = list(map(int, input().split(",")))
    tree = TreeNode(data.pop(0))
    que = [tree]
    while data:
        a_tree = que.pop(0)
        left = data.pop(0)
        right = data.pop(0)
        a_tree.left = TreeNode(left) if left != -1 else None
        a_tree.right = TreeNode(right) if right != -1 else None
        if left != -1:
            que.append(a_tree.left)
        if right != -1:
            que.append(a_tree.right)

    end = [[tree.val]]
    stack = [tree]
    the_end = []
    while stack:
        a_tree = stack.pop()
        a_end = end.pop()
        if a_tree.right:
            stack.append(a_tree.right)
            _end = a_end[:]
            _end.append(a_tree.right.val)
            end.append(_end)
        if a_tree.left:
            stack.append(a_tree.left)
            _end = a_end[:]
            _end.append(a_tree.left.val)
            end.append(_end)
        if a_tree.left == None and a_tree.right == None:
            if sum(a_end) == n:
                the_end.append(a_end)
    print(the_end)




if __name__ == "__main__":
    main()