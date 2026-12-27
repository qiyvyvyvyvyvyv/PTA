"""
给定链式队列类和邻接表图类，本题要求实现邻接表图的六度空间理论验证的对应函数。
"""
import queue
from itertools import count
# 7-16 SixDegreesOfSeparation-未修改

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
            count += 1
            BFSv(graph, v, visited)
            print()  # 若要求每个连通集占一行，则在行末添加回车换行
    if count == 1:
        return True
    else:
        print(f"This graph has {count} connected components.")
        return False

def SixDegreesOfSeparation(graph, v):
    queue = Queue()
    visited = [False] * graph['n_verts']
    visited[v] = True
    queue.put(v)
    for i in range(6):
        queue2 = Queue()
        while not queue.empty():
            u = queue.queue[0]
            queue.get()
            p = graph['ver_list'][u].adj
            while p is not None:
                if not visited[p.dest]:
                    queue2.put(p.dest)
                    visited[p.dest] = True
                p = p.next
        queue = queue2
    count = 0
    for i in visited:
        if i:
            count += 1
    return count / graph['n_verts']

def BuildGraph():
    kMaxVertex = int(input())
    graph = InitGraph(kMaxVertex, False)
    n = int(input())  # n:顶点数;m:边数
    m = int(input())
    graph['n_verts'] = n
    for _ in range(m):
        u, v = [int(i) for i in input().split()[:2]]
        InsertEdge(graph, u, v, 1)
    return graph


def main():
    graph = BuildGraph()
    v = int(input())
    print(f"{SixDegreesOfSeparation(graph, v) * 100:.2f}%")


main()