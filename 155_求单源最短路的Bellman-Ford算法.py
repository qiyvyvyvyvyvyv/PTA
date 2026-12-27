"""
给定邻接矩阵图类，本题要求实现邻接矩阵图的Bellman-Ford算法求单源最短路的对应函数。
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

def BellmanFord(graph, s, dist):
    dist[s] = 0

    is_changed = True
    for _ in range(graph.n_verts - 1):

        is_changed = False
        for i in range(graph.n_verts):
            for j in range(graph.n_verts):
                if graph.edge_matrix[i][j] != graph.no_edge_value:
                    new_dist = dist[i] + graph.edge_matrix[i][j]
                    if new_dist < dist[j]:
                        dist[j] = new_dist
                        is_changed = True

        if not is_changed:
            break

    is_changed = False
    for i in range(graph.n_verts):
        for j in range(graph.n_verts):
            if graph.edge_matrix[i][j] != graph.no_edge_value:
                new_dist = dist[i] + graph.edge_matrix[i][j]
                if new_dist < dist[j]:
                    dist[j] = new_dist
                    is_changed = True

    if not is_changed:
        return True
    return False

def main():
    graph = BuildGraph()
    dist = [float('inf')] * graph.n_verts
    ret = BellmanFord(graph, 0, dist)
    if ret != False:
        print("BF returns True")
        for v in range(graph.n_verts):
            print("dist[{}] = {}".format(v, dist[v]))
    else:
        print("BF returns False")


main()