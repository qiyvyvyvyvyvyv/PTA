"""
给定有向加权图G，和4个顶点u, v, s, t。
假设图G中所有边的权值都非负。设计一个算法来判定“从u到v的最短路径”和“从s到t的最短路径”是否存在一个交点w。
也即，顶点w是u到v的最短路径上的一个顶点，同时也是s到t的最短路径上的一个顶点。
注意：最短路径包含两个端点；一对顶点间的最短路径可能不止一条，求交点时必须将所有最短路径考虑在内；
"""
from collections import deque
from sys import path

kMaxVertex = 500
kMaxNum = float('inf')

class MGraph():
    def __init__(self, n_verts, m_edges, no_edge_value, directed) -> None:
        self.n_verts = n_verts
        self.m_edges = m_edges
        self.dist_matrix = [[no_edge_value for _ in range(n_verts)] for _ in range(n_verts)]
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

import heapq
from collections import deque

def FindIntersection(graph, u, v, s, t):
    n = graph.n_verts
    inf = graph.no_edge_value

    def Dijkstra(start):
        dist = [inf] * n
        parents = [[] for _ in range(n)]
        visited = [False] * n

        dist[start] = 0
        heap = [(0, start)]

        while heap:
            du, x = heapq.heappop(heap)

            if du != dist[x] or visited[x]:
                continue

            visited[x] = True

            for y in range(n):
                if ExistEdge(graph, x, y):
                    alt = du + graph.dist_matrix[x][y]

                    if alt < dist[y]:
                        dist[y] = alt
                        parents[y] = [x]
                        heapq.heappush(heap, (alt, y))
                    elif alt == dist[y]:
                        # 又发现一条同样短的路，记录这个前驱
                        parents[y].append(x)

        return dist, parents

    def mark_shortest_path(start, target, dist, parents):
        """标记所有可能出现在 start -> target 最短路径上的结点"""
        marked = [False] * n

        if dist[target] == inf:
            return marked

        marked[target] = True
        marked[start] = True
        queue = deque([target])

        # 从终点沿所有的最短路径前驱反向搜索
        while queue:
            x = queue.popleft()

            for p in parents[x]:
                if not marked[p]:
                    marked[p] = True
                    queue.append(p)

        return marked

    dist_u, parents_u = Dijkstra(u)
    dist_s, parents_s = Dijkstra(s)

    on_uv = mark_shortest_path(u, v, dist_u, parents_u)
    on_st = mark_shortest_path(s, t, dist_s, parents_s)

    return [i for i in range(n) if on_uv[i] and on_st[i]]

def main():
    n, m, u, v, s, t = map(int, input().split())

    graph = InitGraph(kMaxVertex, kMaxNum, True)

    for _ in range(m):
        x, y, dist = map(int, input().split())
        InsertEdge(graph, x - 1, y - 1, dist)

    intersection = FindIntersection(graph, u - 1, v - 1, s - 1, t - 1)

    if not intersection:
        print("No Intersection")
    else:
        print(" ".join(map(str, map(lambda x: x + 1, intersection))))

if __name__ == "__main__":
    main()
