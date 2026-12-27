"""
提供邻接表图类，本题要求实现邻接表图的利用深度优先遍历计算dfn和low的值、求割点的Tarjan算法和求割边的Tarjan算法的对应函数。
"""
# -*- coding: utf-8 -*-

# 算法22-24 双连通分量
class EdgeNode:
    def __init__(self, dest, weight):
        self.dest = dest  # 边的另一端点编号
        self.weight = weight  # 权重
        self.next = None  # 线性表中下一个元素的位置

class HeadNode:
    def __init__(self, adj=None, data=None):
        self.adj = adj  # 邻接表头指针
        self.data = data  # 存储顶点信息

def InitGraph(kMaxVertex, directed):
    graph = {
        'n_verts': 0,  # 顶点数
        'm_edges': 0,  ## 边数
        'ver_list': [HeadNode() for _ in range(kMaxVertex)],  # 存储顶点邻接表
        'directed': directed  # true为有向图，false为无向图
    }
    return graph

class EulerNode:
    def __init__(self, ver, next_node):
        self.ver = ver
        self.next = next_node

class CircPtrNode:
    def __init__(self, first, last):
        self.first = first
        self.last = last

def InsertEdge(graph, u, v, weight=1):
    if not ExistEdge(graph, u, v):
        p = EdgeNode(v, weight)
        p.next = graph['ver_list'][u].adj
        graph['ver_list'][u].adj = p
        graph['m_edges'] += 1
        if not graph['directed']:
            p = EdgeNode(u, weight)
            p.next = graph['ver_list'][v].adj
            graph['ver_list'][v].adj = p

# 算法7-8: 判断边是否存在  ExistEdge(graph, u, v)
def ExistEdge(graph, u, v):
    p = graph['ver_list'][u].adj
    while p is not None and p.dest != v:
        p = p.next
    return p is not None

# 算法7-22：利用深度优先遍历计算dfn和low的值 DfnAndLow(graph,v,parent)
def DfnAndLow(graph, v, parent):
    global dfn, low, count, parents, visited, points
    visited[v] = True
    dfn[v] = low[v] = count + 1
    parents[v] = parent
    count += 1
    p = graph['ver_list'][v].adj
    while p is not None:
        if not visited[p.dest]:
            DfnAndLow(graph, p.dest, v)
            low[v] = min(low[v], low[p.dest])
        elif p.dest != parent:
            low[v] = min(low[v], dfn[p.dest])
        p = p.next

# 算法7-23：求割点的Tarjan算法 ArticulationPoint (graph, start)
def ArticulationPoint(graph, start):
    global dfn, low, count, parents, visited, points
    n = graph['n_verts']
    visited = [False] * n
    points = [False] * n
    parents = [-1] * n
    count = 0

    # 图不一定连通：先 start 所在分量，再依次处理其余分量
    for s in [start] + [v for v in range(n) if v != start]:
        if not visited[s]:
            DfnAndLow(graph, s, -1)

    # 找出每棵 DFS 树的根
    roots = [v for v in range(n) if visited[v] and parents[v] == -1]
    is_root = [False] * n
    for r in roots:
        is_root[r] = True

    # 一遍扫描：统计孩子数 + 判非根割点
    child = [0] * n
    for v in range(n):
        if not visited[v] or parents[v] == -1:
            continue
        u = parents[v]
        child[u] += 1
        if not is_root[u] and low[v] >= dfn[u]:
            points[u] = True

    # 根是割点 <=> 至少两棵子树
    for r in roots:
        if child[r] >= 2:
            points[r] = True

# 算法7-24：求割边的Tarjan算法 ArticulationEdge(graph, start)
def ArticulationEdge(graph, start):
    global dfn, low, parents
    for v in range(graph['n_verts']):
        u = parents[v]
        if u != -1 and low[v] > dfn[u]:
            print(f"({graph['ver_list'][u].data},{graph['ver_list'][v].data})")

# def ArticulationEdge(graph, start):
#     global dfn, low, count, parents, visited
#     visited = [False for i in range(graph['n_verts'])]
#     count = 0
#     DfnAndLow(graph, start, -1)
#     for v in range(graph['n_verts']):
#         u = parents[v]
#         if u != -1 and low[v] > dfn[u]:
#             print(f"({graph['ver_list'][u].data}, {graph['ver_list'][v].data})")

def BuildGraph():
    kMaxVertex = int(input())
    graph = InitGraph(kMaxVertex, False)
    n, m = map(int, input().split())
    data = list(map(str, input().split()))
    for v in range(n):
        graph['ver_list'][v] = HeadNode(None, data[v])
        graph['n_verts'] += 1
    for _ in range(m):
        u, v = map(int, input().split()[:2])
        InsertEdge(graph, u, v)
    return graph

def main():
    global dfn, low, count, parents, visited, points
    graph = BuildGraph()  # BuildGraphAuto()
    dfn = [0] * graph['n_verts']
    low = [0] * graph['n_verts']
    parents = [-1] * graph['n_verts']
    visited = [False] * graph['n_verts']
    count = 0
    points = [False] * graph['n_verts']
    ArticulationPoint(graph, 0)
    for v in range(graph['n_verts']):
        if points[v]:
            print(graph['ver_list'][v].data, end="")
    print()
    ArticulationEdge(graph, 0)


main()