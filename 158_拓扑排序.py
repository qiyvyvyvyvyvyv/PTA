"""
给定链式队列类和邻接表图类，本题要求实现验证邻接表图的拓扑排序存在性的对应函数。
"""
from queue import Queue
kMaxVertex = 10000

class EdgeNode:
    def __init__(self, dest, weight):
        self.dest = dest  # 边的另一端点编号
        self.weight = weight  # 权重
        self.next = None  # 线性表中下一个元素的位置

class HeadNode:
    def __init__(self):
        self.adj = None  # 邻接表头指针
        self.data = None  # 存储顶点信息

def InitGraph(kMaxVertex, directed):
    graph = {  # 用字典作为图的存储结构
        'n_verts': 0,  # 顶点数
        'm_edges': 0,  ## 边数
        'ver_list': [HeadNode() for _ in range(kMaxVertex)],  # 存储顶点邻接表
        'directed': directed  # True为有向图，False为无向图
    }
    return graph

# 算法7-7: 返回图中顶点的第一个邻接顶点 FirstAdjVert(graph,v)
def FirstAdjVert(graph, v):
    if 0 <= v < graph['n_verts'] and graph['ver_list'][v].adj is not None:
        return graph['ver_list'][v].adj.dest
    else:
        return None

# 算法7-8: 判断边是否存在  ExistEdge(graph, u, v)
def ExistEdge(graph, u, v):
    p = graph['ver_list'][u].adj
    while p is not None and p.dest != v:
        p = p.next
    return p is not None

# 算法7-9: 向图中插入边 InsertEdge(graph, u,v,weight)
def InsertEdge(graph, u, v, weight):
    if not ExistEdge(graph, u, v):
        p = EdgeNode(v, weight)
        p.next = graph['ver_list'][u].adj
        graph['ver_list'][u].adj = p
        graph['m_edges'] += 1
        if not graph['directed']:
            p = EdgeNode(u, weight)
            p.next = graph['ver_list'][v].adj

def BuildGraph():
    n, m = map(int, input().split())
    graph = InitGraph(kMaxVertex, True)
    data = input().split()
    for i in range(n):
        graph['ver_list'][i].data = data[i]
        graph['n_verts'] += 1
    for _ in range(m):
        u, v = map(int, input().split()[:2])
        InsertEdge(graph, u, v, 1)
    return graph

def GetInDegree(graph):
    # 获得graph中每个顶点的入度，存入数组in_degree
    n = graph['n_verts']
    in_degree = [0] * n
    for v in range(n):
        p = graph['ver_list'][v].adj
        while p is not None:  # 邻接点入度增1
            in_degree[p.dest] += 1
            p = p.next
    return in_degree

# 算法8-5：拓扑排序 TopSort(graph, top_s)
def TopSort(graph, top_s):
    n = graph['n_verts']

    que = Queue()
    ru_du = [0] * n

    for i in range(n):
        p = graph['ver_list'][i].adj
        while p is not None:
            ru_du[p.dest] += 1
            p = p.next

    for i in range(n):
        if ru_du[i] == 0:
            que.put(i)

    i = 0
    while not que.empty():
        v = que.get()
        top_s[i] = v
        i += 1
        p = graph['ver_list'][v].adj
        while p is not None:
            ru_du[p.dest] -= 1
            if ru_du[p.dest] == 0:
                que.put(p.dest)
            p = p.next
    return all(ru_du[i] == 0 for i in range(n))

def main():
    graph = BuildGraph()
    top_s = [0 for i in range(graph['n_verts'])]
    ret = TopSort(graph, top_s)
    if ret == True:
        print('This graph can be topologically sorted! ')
        print("Topsort result:", end=' ')
        for i in range(graph['n_verts']):
            print(graph['ver_list'][top_s[i]].data, end=" ")
    else:
        print('The graph has circle!')


main()
