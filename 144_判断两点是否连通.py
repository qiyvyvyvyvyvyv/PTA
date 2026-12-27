"""
给定稀疏图graph中任意两点u和v，请判断是否存在从u到v的路径。
"""
from encodings.quopri_codec import quopri_encode


class Vertex:
    def __init__(self, val):
        self.val = val
        self.adj = []  # 假设这里是邻接表的表示方法

class Graph:
    def __init__(self, n_verts, edges):
        self.n_verts = n_verts
        self.ver_list = [Vertex(i) for i in range(n_verts)]
        for edge in edges:
            self.ver_list[edge[0]].adj.append(edge[1])

def ExistPath(graph, u, v):
    visited = []
    for i in range(graph.n_verts):
        false = [False] * len(graph.ver_list[i].adj)
        visited.append(false)
    queue = [u]
    while queue:
        u = queue.pop(0)
        if u == v:
            return True
        for i, nv in enumerate(graph.ver_list[u].adj):
            if not visited[u][i]:
                visited[u][i] = True
                queue.append(nv)
    return False

def main():
    n_verts, n_edges = map(int, input().split())
    edges = [list(map(int, input().split())) for _ in range(n_edges)]
    graph = Graph(n_verts, edges)

    n_queries = int(input())
    for _ in range(n_queries):
        u, v = map(int, input().split())
        if ExistPath(graph, u, v):
            print("Yes")
        else:
            print("No")

main()