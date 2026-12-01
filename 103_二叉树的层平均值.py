"""
你在一家大型跨国企业担任人力资源数据分析师，负责开发智能化的组织绩效评估系统。
公司采用典型的树形组织架构：CEO位于顶层，下设各部门总监，再往下是部门经理、项目主管...，最底层是普通员工。
为了制定更科学的薪酬策略和晋升计划，公司需要深入分析不同管理层级的绩效表现。
HR部门提出了一个重要需求：计算企业组织架构中每个管理层级的平均绩效得分。给定企业的树形组织架构（以二叉树形式表示），
需要以数组形式返回每一层员工的平均绩效得分，精度要求在小数点后5位
"""
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

def main():
    val = list(map(float, input().split(',')))
    if not val:
        return
    the_tree = TreeNode(val.pop(0))
    que = [the_tree]
    while que:
        tree = que.pop(0)
        left, right = val.pop(0) if val else -1, val.pop(0) if val else -1
        tree.left = TreeNode(left) if left != -1 else None
        tree.right = TreeNode(right) if right != -1 else None
        if tree.left:
            que.append(tree.left)
        if tree.right:
            que.append(tree.right)
    avg_list = []
    que = [the_tree]
    while que:
        a_list = []
        while que:
            a_list.append(que.pop(0))
        sum = 0
        for i in range(len(a_list)):
            sum += a_list[i].val
            if a_list[i].left:
                que.append(a_list[i].left)
            if a_list[i].right:
                que.append(a_list[i].right)
        avg_list.append(sum / len(a_list))
    print("[", end="")
    for i in range(len(avg_list)):
        if i == len(avg_list) - 1:
            print(f"{avg_list[i]:.5f}", end="")
        else:
            print(f"{avg_list[i]:.5f},", end="")
    print("]", end="")

if __name__ == "__main__":
    main()