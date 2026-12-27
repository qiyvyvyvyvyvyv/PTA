"""
给定二部图类，本题要求实现二部图的最大匹配算法的对应函数。
"""
class BiGraph:
    def __init__(self, u_size, v_size):
        self.n_u_verts = u_size
        self.n_v_verts = v_size
        self.m_edges = 0
        self.edge_matrix = [[False for _ in range(v_size)] for _ in range(u_size)]

# 初始化一个空的图
def InitGraph(u_size, v_size):
    bigraph = BiGraph(u_size, v_size)
    return bigraph

# 向图中插入有向边<u,v>
def InsertEdge(graph, u, v):
    if 0 <= u < graph.n_u_verts and 0 <= v < graph.n_v_verts:
        graph.edge_matrix[u][v] = True
        graph.m_edges += 1

# 构建图
def BuildGraph():
    nu, nv, m = map(int, input().split())
    bigraph = BiGraph(nu, nv)
    for _ in range(m):
        u, v = map(int, input().split()[:2])
        InsertEdge(bigraph, u, v)
    return bigraph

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

# 测试函数
def main():
    bigraph = BuildGraph()
    match = [ -1 for i in range(bigraph.n_v_verts)]
    n_match = MaximumMatch(bigraph, match)
    print("最大匹配值 =",n_match )

main()
