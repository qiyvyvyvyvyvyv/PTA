"""
图7-1哥尼斯堡的“七桥问题”
能否走过这样的七座桥，而且每桥只走过一次？瑞士数学家欧拉(Leonhard Euler，1707—1783)最终解决了这个问题，并由此创立了拓扑学。
这个问题如今可以描述为判断欧拉回路是否存在的问题。
欧拉回路是指不令笔离开纸面，可画过图中每条边仅一次，
且最终回到起点的一条回路。现给定一个无向图，问是否存在欧拉回路？
"""
class MGraphNode:
    def __init__(self, n_verts, m_edges, edge_matrix, visited, no_edge_value, directed):
        self.n_verts = n_verts
        self.m_edges = m_edges
        self.edge_matrix = edge_matrix
        self.visited = visited
        self.no_edge_value = no_edge_value
        self.directed = directed
def InitGraph(kMaxVertex, no_edge_value, directed):
    graph = MGraphNode(0,0,{},{},no_edge_value, directed)
    graph.n_verts = 0
    graph.m_edges = 0
    graph.edge_matrix = [[no_edge_value] * kMaxVertex for _ in range(kMaxVertex)]
    graph.visited = [False] * kMaxVertex
    return graph

def ExistEdge(graph, u, v):
    return graph.edge_matrix[u][v] != graph.no_edge_value

def InsertEdge(graph, u, v, weight=1):
    graph.edge_matrix[u][v] = weight
    graph.m_edges += 1

def BuildGraph():
    kMaxN = 1000
    graph = InitGraph(kMaxN, 0, False)
    n, m = map(int, input().split())
    graph.n_verts = n
    for v in range(n):
        graph.visited[v] = False
    for _ in range(m):
        u, v = map(int, input().split())
        InsertEdge(graph, u-1, v-1, 1)
        if graph.directed == False:
            InsertEdge(graph, v-1, u-1, 1)
    return graph

def DFSv(graph, v):
    graph.visited[v] = True
    for u in range(graph.n_verts):
        if graph.edge_matrix[v][u] != graph.no_edge_value and not graph.visited[u]:
            DFSv(graph, u)

def IsConnected(graph):
    DFSv(graph, 0)
    for v in range(graph.n_verts):
        if not graph.visited[v]:
            return False
    return True

def CheckDegrees(graph):
    for i in range(graph.n_verts):
        degree = 0
        for j in range(graph.n_verts):
            if graph.edge_matrix[i][j] != graph.no_edge_value:
                degree += 1
        if degree % 2 != 0:
            return False
    return True

def main():
    graph = BuildGraph()
    if IsConnected(graph):
        if CheckDegrees(graph):
            print("1")  # All vertices have even degrees
        else:
            print("0")  # Odd degree vertices found
    else:
        print("0")  # Graph is not connected

main()