"""
在 520 这个日子里，没有比开发一个约会 App 更合适做的事情了。
这个软件的需求很简单，用户输入自己的性别、想要约会的异性的年龄范围 [a, b]、身高范围 [c, d]，
你要帮所有用户匹配出系统中满足其约会条件的异性。
注意：双方性别、年龄、身高的要求必须全都符合对方的要求才可以；每人最多只能匹配一位异性。
当然，同时让每个人都满意的目标其实很难达到，你只要尽力配成最多对就可以了。
"""
class Bigraph:
    def __init__(self, n_u, n_v):
        self.n_u_verts = n_u
        self.n_v_verts = n_v
        self.edge_matrix = [[False] * n_v for _ in range(n_u)]

def BuildBigraph(bro, girl):
    bigraph = Bigraph(len(bro), len(girl))

    for u in range(len(bro)):
        # 男生：年龄、身高、期望女方年龄下限、上限、身高下限、上限
        age_b, height_b, a_b, b_b, c_b, d_b = bro[u]

        for v in range(len(girl)):
            # 女生：年龄、身高、期望男方年龄下限、上限、身高下限、上限
            age_g, height_g, a_g, b_g, c_g, d_g = girl[v]

            # 双方都必须满足对方的年龄、身高要求
            if (a_b <= age_g <= b_b and c_b <= height_g <= d_b
                    and a_g <= age_b <= b_g and c_g <= height_b <= d_g):
                bigraph.edge_matrix[u][v] = True

    return bigraph

def main():
    n = int(input())
    bro = []
    girl = []

    for i in range(n):
        l = list(map(int, input().split()))
        if l[0] == 1:
            bro.append(l[1:])
        else:
            girl.append(l[1:])

    bigraph = BuildBigraph(bro, girl)

    # match[v] = 右侧女生v当前匹配的男生编号，-1表示未匹配
    match = [-1] * len(girl)

    print(MaximumMatch(bigraph, match))

# 算法8-8：找二部图匹配的增广路径
def FindAugmentingPath(bigraph, match, u, visited):
    # 遍历右侧所有顶点v，尝试给u找配对
    for v in range(bigraph.n_v_verts):
        # u和v之间有边，且本轮查找中v还没被尝试过
        if bigraph.edge_matrix[u][v] and not visited[v]:
            visited[v] = True  # 标记已访问，防止递归重复腾同一个位置死循环
            # 情况1：v没被配对，直接配对成功
            # 情况2：v当前配对的左侧顶点match[v]，能找到其他下家，把v腾出来
            if match[v] == -1 or FindAugmentingPath(bigraph, match, match[v], visited):
                match[v] = u
                return True
    # 所有v都尝试完，找不到增广路径
    return False

#  算法8-7：求解二部图最大匹配的匈牙利算法
def MaximumMatch(bigraph, match):
    match_count = 0
    # 依次给左侧每个顶点找配对
    for u in range(bigraph.n_u_verts):
        # 每个顶点独立查找，visited必须每轮重置
        visited = [False] * bigraph.n_v_verts
        if FindAugmentingPath(bigraph, match, u, visited):
            match_count += 1
    return match_count

main()