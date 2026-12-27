"""
给定一个带权无向图，如果是连通图，则至少存在一棵最小生成树，
有时最小生成树并不唯一。本题就要求你计算最小生成树的总权重，并且判断其是否唯一。
"""
import heapq

kMaxVertex = 500
kMaxNum = float('inf')

class MGraph():
    def __init__(self, n_verts, m_edges, no_edge_value, directed) -> None:
        self.n_verts = n_verts
        self.m_edges = m_edges
        self.dist_matrix = [
            [no_edge_value for _ in range(n_verts)]
            for _ in range(n_verts)
        ]
        self.no_edge_value = no_edge_value
        self.directed = directed

def InitGraph(kMaxVertex, no_edge_value, directed):
    graph = MGraph(kMaxVertex, 0, no_edge_value, directed)
    return graph

def ExistEdge(graph, u, v):
    if u < graph.n_verts and v < graph.n_verts:
        if u != v and graph.dist_matrix[u][v] != graph.no_edge_value:
            return True
    return False

def InsertEdge(graph, u, v, dist):
    if not ExistEdge(graph, u, v):
        graph.dist_matrix[u][v] = dist
        graph.m_edges += 1
        if not graph.directed:
            graph.dist_matrix[v][u] = dist

def BuildGraph():
    n, m = map(int, input().split())
    graph = InitGraph(n, kMaxNum, False)

    for _ in range(m):
        u, v, dist = map(int, input().split())
        InsertEdge(graph, u - 1, v - 1, dist)

    return graph

def Solve():
    graph = BuildGraph()
    n = graph.n_verts

    # 只取上三角，避免无向边被保存两次；编号保持从 0 开始
    edges = []
    for u in range(n):
        for v in range(u + 1, n):
            w = graph.dist_matrix[u][v]
            if w != graph.no_edge_value:
                edges.append((u, v, w))

    weight, is_tree, unique = Kruskal(n, edges)

    if is_tree:
        print(weight)
        # 原题要求输出 Yes / No；如果题目要求布尔值，改成 print(unique)
        print("Yes" if unique else "No")
    else:
        print("No MST")
        print(weight)

def Kruskal(n, edges):
    # 堆中元素：(权值, u, v)，u、v 已经是 0-based
    heap = [(w, u, v) for u, v, w in edges]
    heapq.heapify(heap)

    parent = list(range(n))
    rank = [0] * n

    total_cost = 0
    used = 0
    unique = True

    while heap:
        w = heap[0][0]

        # 把当前权值相同的边全部取出来，一起处理
        group = []
        while heap and heap[0][0] == w:
            _, u, v = heapq.heappop(heap)
            group.append((u, v))

        # 合并之前，先数有多少条边连接不同的连通分量
        possible = 0
        for u, v in group:
            if Find(parent, u) != Find(parent, v):
                possible += 1

        # 再真正合并这一权值的边
        added = 0
        for u, v in group:
            if Union(parent, rank, u, v):
                added += 1
                total_cost += w
                used += 1

        # 有边本可合并，却因同权边已经连通而没被选，说明同权边成环
        if possible > added:
            unique = False

    if used != n - 1:
        # 生成森林中有 used 条边，所以连通分量数是 n - used
        return n - used, False, unique

    return total_cost, True, unique

def Union(parent, rank, x, y):
    x_root = Find(parent, x)
    y_root = Find(parent, y)

    if x_root == y_root:
        return False

    if rank[x_root] < rank[y_root]:
        parent[x_root] = y_root
    elif rank[x_root] > rank[y_root]:
        parent[y_root] = x_root
    else:
        parent[y_root] = x_root
        rank[x_root] += 1

    return True

def Find(parent, x):
    # 路径压缩
    while x != parent[x]:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


Solve()