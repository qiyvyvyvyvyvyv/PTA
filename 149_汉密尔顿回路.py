"""
著名的“汉密尔顿（Hamilton）回路问题”是要找一个能遍历图中所有顶点的简单回路（即每个顶点只访问 1 次）。
本题就要求你判断任一给定的回路是否汉密尔顿回路。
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
    graph = MGraphNode(0, 0, None, None, no_edge_value, directed)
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

def BuildGraph(n_verts, edges):
    kMaxVertex = 201
    graph = InitGraph(kMaxVertex, 0, False)
    graph.n_verts = n_verts
    for u, v in edges:
        InsertEdge(graph, u, v, 1)
        if graph.directed == False:
            InsertEdge(graph, v, u, 1)
    return graph

def CheckOneCircuit(graph, a_circuit):
    n_verts = graph.n_verts
    n_path = a_circuit[0]
    v_path = a_circuit[1:]

    if n_path != n_verts + 1 or len(v_path) != n_verts + 1:
        return False

    if v_path[0] != v_path[-1]:
        return False

    v_body = v_path[:-1]
    graph.visited = [False] * len(graph.visited)
    for v in v_body:
        if not (1 <= v <= n_verts) or graph.visited[v]:
            return False
        graph.visited[v] = True

    for i in range(len(v_path) - 1):
        if not ExistEdge(graph, v_path[i], v_path[i + 1]):
            return False

    return True

def is_hamiltonian_circuit(n, m, edges, k, circuits):
    graph = BuildGraph(n, edges)
    for a_circuit in circuits:
        if CheckOneCircuit(graph, a_circuit):
            print("YES")
        else:
            print("NO")


if __name__ == '__main__':
    n, m = map(int, input().split())
    edges = [list(map(int, input().split())) for _ in range(m)]
    k = int(input())
    circuits = [list(map(int, input().split())) for _ in range(k)]

    # 调用函数检查回路是否是汉密尔顿回路
    is_hamiltonian_circuit(n, m, edges, k, circuits)