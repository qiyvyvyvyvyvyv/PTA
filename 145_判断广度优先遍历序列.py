"""
给定一个无向图和其顶点组成的序列，请设计算法判断这个给定的序列是否可以通过广度优先遍历得到。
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
    kMaxN = 6
    graph = InitGraph(kMaxN, 0, False)
    n, m = map(int, input().split())
    graph.n_verts = n
    for v in range(n):
        graph.visited[v] = False
    for _ in range(m):
        u, v = map(int, input().split())
        InsertEdge(graph, u, v, 1)
        if graph.directed == False:
            InsertEdge(graph, v, u, 1)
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

def IsBFS( graph, ver ):
    if graph.n_verts != len(ver):
        return False

    seen = [False] * graph.n_verts
    for x in ver:
        if not (0 <= x < graph.n_verts) or seen[x]:
            return False
        seen[x] = True

    if graph.n_verts == 0:
        return True

    pos = [0] * graph.n_verts
    for i, x in enumerate(ver):
        pos[x] = i

    visited = [False] * graph.n_verts

    while ver:
        start = ver[0]
        stack = [start]
        visited[start] = True
        while stack:
            v = stack.pop(0)
            u = ver.pop(0)
            if v != u:
                return False
            children = []
            for u in range(graph.n_verts):
                if graph.edge_matrix[v][u] != graph.no_edge_value and not visited[u]:
                    visited[u] = True
                    children.append(u)

            children.sort(key=lambda x: pos[x])
            for u in children:
                stack.append(u)


    if visited == [True] * graph.n_verts:
        return True
    return False


def main():
    graph = BuildGraph()
    n_queries = int(input())
    for _ in range(n_queries):
        ver = list(map(int, input().split()))
        if IsBFS(graph, ver):
            print("Yes")
        else:
            print("No")

main()