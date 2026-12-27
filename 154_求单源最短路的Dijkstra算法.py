"""
给定邻接矩阵图类，本题要求实现邻接矩阵图的Dijkstra算法求单源最短路的对应函数。
"""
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

def Dijkstra(graph, s, path, dist):
    n = graph.n_verts
    visited = [False] * n

    dist[s] = 0
    path[s] = s

    for _ in range(n):
        min_v = -1
        min_dist = float('inf')
        for i in range(n):
            if not visited[i] and dist[i] < min_dist:
                min_dist = dist[i]
                min_v = i

        if min_v == -1:
            break

        visited[min_v] = True
        for i in range(n):
            if graph.edge_matrix[min_v][i] != graph.no_edge_value:
                new_dist = dist[min_v] + graph.edge_matrix[min_v][i]
                if new_dist < dist[i]:
                    dist[i] = new_dist
                    path[i] = min_v


def BuildGraph():
    n_verts, m_edges = map(int, input().split())
    graph = InitGraph(n_verts, float('inf'), True)
    graph.n_verts = n_verts
    for _ in range(m_edges):
        u, v, weight = map(int, input().split())
        InsertEdge(graph, u, v, weight)
    return graph

def main():
    graph = BuildGraph()
    path = [-1] * graph.n_verts
    dist = [float('inf')] * graph.n_verts
    Dijkstra(graph, 0, path, dist)
    for v in range(graph.n_verts):
        print(f"v[{v}]: dist={dist[v]}, path={path[v]}")

main()