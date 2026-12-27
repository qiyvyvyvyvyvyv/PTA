"""
给定邻接矩阵图类，本题要求实现邻接矩阵图的Prim算法求最小生成树的对应函数。
"""
#代码8-4 求最小生成树的Prim算法
kMaxV = 1001   # 最多顶点数
parent = [None] * kMaxV

class MGraph:
    def __init__(self, kMaxVertex, no_edge_value, directed):
        self.n_verts = 0
        self.m_edges = 0
        self.edge_matrix = [[no_edge_value if i != j else 0 for j in range(kMaxVertex)] for i in range(kMaxVertex)]
        self.ver_list = [None] * kMaxVertex
        self.no_edge_value = no_edge_value
        self.directed = directed

def InitGraph( kMaxVertex, no_edge_value, directed):
    graph = MGraph(kMaxVertex, no_edge_value, directed)
    return graph

def ExistEdge(graph, u, v):
    ret = False
    if u < graph.n_verts and v < graph.n_verts:
        if u != v and graph.edge_matrix[u][v] != graph.no_edge_value:
            ret = True
    return ret

def InsertEdge(graph, u, v, weight):
    if not ExistEdge(graph, u, v):
        graph.edge_matrix[u][v] = weight
        graph.m_edges += 1
        if not graph.directed:
            graph.edge_matrix[v][u] = weight

def BuildGraph():
    n, m = map(int, input().split())
    graph = InitGraph( n, float('inf'), False)
    graph.n_verts = n
    for _ in range(m):
        u, v, weight = map(int, input().split())
        InsertEdge(graph, u, v, weight)
    return graph

import heapq


def Prim(graph):
    global parent

    n = graph.n_verts
    parent = [None] * n

    dist = [graph.no_edge_value] * n
    dist[0] = 0

    visited = [False] * n
    heap = [(0, 0)]
    selected_count = 0

    while heap:
        weight, u = heapq.heappop(heap)

        if visited[u]:
            continue

        visited[u] = True
        graph.ver_list[u] = weight
        selected_count += 1

        for v in range(n):
            if u == v:
                continue

            next_weight = graph.edge_matrix[u][v]

            if (
                not visited[v]
                and next_weight != graph.no_edge_value
                and next_weight < dist[v]
            ):
                dist[v] = next_weight
                parent[v] = u
                graph.ver_list[v] = next_weight
                heapq.heappush(heap, (next_weight, v))

    if selected_count != n:
        return None

    parent[0] = None
    graph.ver_list[0] = None

    return sum(graph.ver_list[1:n])




def main():
    graph = BuildGraph()
    print("total weight =", Prim(graph))
    if Prim(graph) != None:
        for u in range(graph.n_verts):
            print(parent[u],end=" ")
main()
