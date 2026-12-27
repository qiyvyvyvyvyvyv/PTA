"""
给定链式队列类和邻接表图类和上题实现的拓扑排序算法，本题要求实现邻接表图的求途中关键活动的对应函数。
"""
from queue import Queue

NIL = -1  # 顶点不存在时的返回值
kMaxVertex = 100

class EdgeNode:
    def __init__(self, dest, weight=1, next_node=None):
        self.dest = dest
        self.weight = weight
        self.next = next_node

class HeadNode:
    def __init__(self, adj=None, data=''):
        self.adj = adj
        self.data = data

class LGraph:
    def __init__(self, n_verts, m_edges, ver_list, directed):
        self.n_verts = n_verts
        self.m_edges = m_edges
        self.ver_list = ver_list
        self.directed = directed

def InitGraph( kMaxVertex, directed):
    ver_list = [HeadNode() for _ in range(kMaxVertex)]
    graph = LGraph(0,0,ver_list,directed)
    return graph

def ExistEdge(graph, u, v):
    p = graph.ver_list[u].adj
    while p is not None and p.dest != v:
        p = p.next
    return p is not None

def InsertEdge(graph, u, v,weight):
    if not ExistEdge(graph, u, v):
        p = EdgeNode(v, weight, graph.ver_list[u].adj)
        graph.ver_list[u].adj = p
        graph.m_edges += 1
        if not graph.directed:
            p = EdgeNode(u, weight, graph.ver_list[v].adj)
            graph.ver_list[v].adj = p

def BuildGraph():
    kMaxVertex = int(input())
    n, m = map(int, input().split())
    graph = InitGraph( kMaxVertex, True)
    graph.n_verts = n
    for _ in range(m):
        u, v, weight= map(int, input().split())
        InsertEdge(graph, u, v,weight)
    return graph

def GetInDegree(graph):
    # 获得graph中每个顶点的入度，存入数组in_degree
    n = graph.n_verts
    in_degree = [0] * n
    for v in range(n):
        in_degree[v] = 0
    for v in range(n):
        p = graph.ver_list[v].adj
        while p is not None: #邻接点入度增1
            in_degree[p.dest] += 1
            p = p.next
    return in_degree

#算法8-5：拓扑排序 TopSort(graph, top_s)
def TopSort(graph):
    n = graph.n_verts
    top_s = [0] * n
    count_v = 0 #记录已经输出的顶点数
    queue = Queue() #使用队列记录加入拓扑排序的顶点
    in_degree = GetInDegree(graph) #获得graph中每个顶点的入度，存入数组in_degree
    for v in range(n):
        if in_degree[v] == 0:
            queue.put(v)
    while not queue.empty():
        u = queue.get()
        top_s[count_v] = u
        count_v += 1
        p = graph.ver_list[u].adj
        while p is not None:
            v = p.dest #对于u的每条发出的边<u,v>
            in_degree[v] -= 1 #删除<u,v>，故v的入度减1
            if in_degree[v] == 0:
                queue.put(v)
            p = p.next
    if count_v == n:
        ret = True
    else:
        ret = False
    return (ret,top_s)

#算法8-6：求图中关键活动 CriticalAnalysis (graph)
def CriticalAnalysis(graph):
    n = graph.n_verts

    in_degree = GetInDegree(graph)
    num = 0
    for i in range(n):
        if in_degree[i] == 0:
            num += 1
    if num > 1:
        return False

    num = 0
    for i in range(n):
        if graph.ver_list[i].adj is None:
            num += 1
    if num != 1:
        return False

    ret, top_s = TopSort(graph)
    if not ret:
        return False

    m = graph.m_edges

    ve = [0] * n
    vl = [float('inf')] * n
    e = [0] * m
    l = [0] * m
    d = [0] * m

    for i in range(n - 1):
        p = graph.ver_list[top_s[i]].adj
        while p is not None:
            j = p.dest
            ve[j] = max(ve[j], ve[top_s[i]] + p.weight)
            p = p.next



    vl[n - 1] = ve[n - 1]
    for i in range(n - 2, -1, -1):
        p = graph.ver_list[top_s[i]].adj
        while p is not None:
            if vl[top_s[i]] == float('inf'):
                vl[top_s[i]] = vl[p.dest] - p.weight
            else:
                vl[top_s[i]] = min(vl[top_s[i]], vl[p.dest] - p.weight)
            p = p.next

    j = 0
    for i in range(n):
        p = graph.ver_list[top_s[i]].adj
        while p is not None:
            e[j] = (ve[top_s[i]], top_s[i], p.dest)
            j += 1
            p = p.next

    j = 0
    for i in range(n):
        p = graph.ver_list[top_s[i]].adj
        while p is not None:
            l[j] = (vl[p.dest] - p.weight, top_s[i], p.dest)
            j += 1
            p = p.next

    for i in range(m):
        d[i] = l[i][0] - e[i][0]

    for i in range(m):
        if d[i] == 0:
            print(f"<{e[i][1]}, {e[i][2]}>")

    return True

def main():
    graph = BuildGraph()
    print("关键路径分析结果为", CriticalAnalysis(graph))

main()