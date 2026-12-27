"""
给定邻接矩阵图类，本题要求实现邻接矩阵图获取顶点个数、判断边是否存在、找到顶点v的第一个邻接点、插入边、删除边、删除顶点六种操作的对应函数。
"""
class MGraph:
    def __init__(self, kMaxVertex, no_edge_value, directed):
        self.n_verts = 0  # 顶点数
        self.m_edges = 0  # 边数
        self.edge_matrix = [[no_edge_value] * kMaxVertex for _ in range(kMaxVertex)]  # 邻接矩阵
        self.ver_list = [None] * kMaxVertex  # 存储顶点信息
        self.no_edge_value = no_edge_value  # 表述没有边时的权重值
        self.directed = directed  # True为有向图，False为无向图


def InitGraph(kMaxVertex, no_edge_value, directed):
    graph = MGraph(kMaxVertex, no_edge_value, directed)
    return graph

def NumberOfEdges(graph):
    return graph.m_edges

def NumberOfEdges(graph):
    return graph.m_edges

def NumberOfVerts(graph):
    return graph.n_verts

def ExistEdge(graph, u, v):
    if u < 0 or u >= graph.n_verts or v < 0 or v >= graph.n_verts:
        return False
    return graph.edge_matrix[u][v] != graph.no_edge_value

def FirstAdjVert(graph, v):
    if v < 0 or v >= graph.n_verts:
        return None
    j = 0
    for weight in graph.edge_matrix[v]:
        if weight != graph.no_edge_value:
            return j
        j += 1
    return None


def InsertEdge(graph, u, v, weight):
    if u < 0 or u >= graph.n_verts or v < 0 or v >= graph.n_verts:
        return
    if graph.edge_matrix[u][v] == graph.no_edge_value:
        graph.edge_matrix[u][v] = weight
        graph.m_edges += 1
        if graph.directed == 0:
            graph.edge_matrix[v][u] = weight


def RemoveEdge(graph, u, v):
    if u < 0 or u >= graph.n_verts or v < 0 or v >= graph.n_verts:
        return
    if graph.edge_matrix[u][v] == graph.no_edge_value:
        return
    graph.edge_matrix[u][v] = graph.no_edge_value
    graph.m_edges -= 1
    if graph.directed == 0:
        graph.edge_matrix[v][u] = graph.no_edge_value


def RemoveVert(graph, v):
    if v < 0 or v >= graph.n_verts:
        print("错误：待删除的顶点不存在。")
        return

    n = graph.n_verts
    no_edge = graph.no_edge_value

    if graph.directed == 1:
        cnt = 0
        for j in range(n):
            if graph.edge_matrix[v][j] != no_edge:
                cnt += 1
        for i in range(n):
            if i != v and graph.edge_matrix[i][v] != no_edge:
                cnt += 1
    else:
        cnt = sum(1 for j in range(n) if graph.edge_matrix[v][j] != no_edge)
    graph.m_edges -= cnt

    last = n - 1

    # 先快照最后一个顶点的行、列，避免原地覆盖互相污染
    row_snapshot = [graph.edge_matrix[last][j] for j in range(n)]
    col_snapshot = [graph.edge_matrix[i][last] for i in range(n)]
    vert_snapshot = graph.ver_list[last]

    for j in range(n):
        graph.edge_matrix[v][j] = row_snapshot[j]
    for i in range(n):
        graph.edge_matrix[i][v] = col_snapshot[i]
    graph.ver_list[v] = vert_snapshot

    # v 与 last 之间的边会落到自环位置，必须清除（本题图无自环）
    graph.edge_matrix[v][v] = no_edge

    for k in range(n):
        graph.edge_matrix[last][k] = no_edge
        graph.edge_matrix[k][last] = no_edge
    graph.ver_list[last] = None

    graph.n_verts -= 1


def BuildGraph():
    # print('kMaxVertex, no_edge_value,directed:')
    kMaxVertex, no_edge_value, directed = map(int, input().split())
    graph = InitGraph(kMaxVertex, no_edge_value, directed)  # 初始化空图
    # print('number of vertices and number of edges:')
    n, m = map(int, input().split())
    # print('vertex information:')
    graph.ver_list = input().split()[:n]  # 读入顶点信息
    graph.n_verts = n  # 设置顶点个数
    # print('edge information:')
    for _ in range(m):
        u, v, weight = map(int, input().split())  # 读入m条边的信息
        InsertEdge(graph, u, v, weight)
    return graph

def PrintGraph(g):
    print("adjacency matrix:")
    for u in range(g.n_verts):
        for v in range(g.n_verts):
            print(g.edge_matrix[u][v], end=" ")
        print()
    print(f"vex num = {NumberOfVerts(g)}, edge num = {NumberOfEdges(g)}")

def main():
    graph = BuildGraph()
    PrintGraph(graph)
    u, v = map(int, input().split())
    print(f"Existence of <{u}, {v}> =", ExistEdge(graph, u, v))
    u, v = map(int, input().split())
    print(f"Existence of <{u}, {v}> = ", ExistEdge(graph, u, v))
    v = int(input())
    print(f"the first adjacent vertex of {v} = {FirstAdjVert(graph, v)}")
    u, v = map(int, input().split())
    RemoveEdge(graph, u, v)
    print(f"Existence of <{u}, {v}> =", ExistEdge(graph, u, v))
    v = int(input())
    RemoveVert(graph, v)
    PrintGraph(graph)

main()