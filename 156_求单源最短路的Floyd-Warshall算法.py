"""
给定邻接矩阵图类，本题要求实现邻接矩阵图的Floyd-Warshall算法求单源最短路的对应函数。
"""
class MGraph:
    def __init__(self, kMaxVertex, no_edge_value, directed):
        self.n_verts = 0
        self.m_edges = 0
        self.edge_matrix = [[no_edge_value if i != j else 0 for j in range(kMaxVertex)] for i in range(kMaxVertex)]
        self.ver_list = [None] * kMaxVertex
        self.no_edge_value = no_edge_value
        self.directed = directed

def InitGraph(kMaxVertex, no_edge_value, directed):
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
    graph = InitGraph(n, float('inf'), True)
    graph.n_verts = n
    for _ in range(m):
        u, v, weight = map(int, input().split())
        InsertEdge(graph, u, v, weight)
    return graph

def FloydWarshall(graph, dist, path):

    n = graph.n_verts
    dist = graph.edge_matrix

    for k in range(n):
        for i in range(n):
            for j in range(n):
                if graph.edge_matrix[i][k] + graph.edge_matrix[k][j] < graph.edge_matrix[i][j]:
                    dist[i][j] = graph.edge_matrix[i][k] + graph.edge_matrix[k][j]
                    path[i][j] = k

    for i in range(n):
        for j in range(n):
            if path[i][j] == 0:
                path[i][j] = None

    return path, dist

def main():
    graph = BuildGraph()  # BuildGraph()
    dist = [[0 for _ in range(graph.n_verts)] for _ in range(graph.n_verts)]
    path = [[0 for _ in range(graph.n_verts)] for _ in range(graph.n_verts)]
    path, dist = FloydWarshall(graph, dist, path)
    print("dist:")
    for u in range(graph.n_verts):
        for v in range(graph.n_verts):
            print(dist[u][v], end=" ")
        print()
    print("path:")
    for u in range(graph.n_verts):
        for v in range(graph.n_verts):
            print(path[u][v], end=" ")
        print()

main()
