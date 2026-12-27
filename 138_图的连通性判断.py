"""
给定链式队列类和邻接表图类即对应的从指定顶点开始广度优先遍历方法函数，本题要求实现邻接表图的连通性的对应函数。
"""
from itertools import count
# 算法7-15
from queue import Queue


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
            graph['ver_list'][v].adj = p


def Visit(graph, v):
    print(graph['ver_list'][v].data, end=' ')


def BFSv(graph, v, visited):
    queue = Queue()
    queue.put(v)
    visited[v] = True
    while not queue.empty():
        u = queue.queue[0]
        queue.get()
        Visit(graph, u)
        p = graph['ver_list'][u].adj
        while p is not None:
            if not visited[p.dest]:
                queue.put(p.dest)
                visited[p.dest] = True
            p = p.next


def BFS(graph):
    visited = [False] * graph['n_verts']
    for v in range(graph['n_verts']):
        if not visited[v]:
            BFSv(graph, v, visited)
            print()  # 若要求每个连通集占一行，则在行末添加回车换行

def IsConnected(graph):
    visited = [False] * graph['n_verts']
    count = 0
    for v in range(graph['n_verts']):
        if not visited[v]:
            BFSv(graph, v, visited)
            print()  # 若要求每个连通集占一行，则在行末添加回车换行
            count += 1
    if count > 1:
        print(f"This graph has {count} connected components.")
        return False
    return True

def BuildGraph():
    kMaxVertex = int(input())
    graph = InitGraph(kMaxVertex, False)
    n, m = map(int, input().split())  # n:顶点数;m:边数
    data = input().split()
    for v in range(n):
        graph['ver_list'][v].data = data[v]
        graph['n_verts'] += 1
    for _ in range(m):
        u, v, weight = map(int, input().split())
        InsertEdge(graph, u, v, weight)
    return graph


def main():
    graph = BuildGraph()
    print(f"The connectivity of this graph is {True if IsConnected(graph) else False}")


main()