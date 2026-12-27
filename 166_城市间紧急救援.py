"""
作为一个城市的应急救援队伍的负责人，你有一张特殊的全国地图。在地图上显示有多个分散的城市和一些连接城市的快速道路。
每个城市的救援队数量和每一条连接两个城市的快速道路长度都标在地图上。
当其他城市有紧急求助电话给你的时候，你的任务是带领你的救援队尽快赶往事发地，同时，一路上召集尽可能多的救援队。
"""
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

def Dijkstra(graph, s, d, rescue_teams):
    n = graph.n_verts

    parent = [-1] * n
    dist = [graph.no_edge_value] * n

    teams = [0] * n
    visited = [False] * n

    dist[s] = 0
    teams[s] = rescue_teams[s]

    heap = [(0, s)]

    while heap:
        du, u = heapq.heappop(heap)

        if visited[u]:
            continue

        visited[u] = True

        for v in range(n):
            if ExistEdge(graph, u, v) and not visited[v]:
                alt = du + graph.dist_matrix[u][v]
                alt_teams = teams[u] + rescue_teams[v]

                if alt < dist[v]:
                    dist[v] = alt
                    teams[v] = alt_teams
                    parent[v] = u
                    heapq.heappush(heap, (alt, v))

                elif alt == dist[v] and alt_teams > teams[v]:
                    teams[v] = alt_teams
                    parent[v] = u
                    heapq.heappush(heap, (alt, v))

    path = []
    cur = d
    while cur != -1:
        path.append(cur)
        cur = parent[cur]
    path.reverse()

    return dist[d], teams[d], path

def main():
    n, m, s, d = map(int, input().split())
    rescue_teams = list(map(int, input().split()))
    graph = InitGraph(n, kMaxNum, False)

    for _ in range(m):
        u, v, dist = map(int, input().split())
        InsertEdge(graph, u, v, dist)

    length, count, path = Dijkstra(graph, s, d, rescue_teams)

    print(f"{length} {count}")
    print(" ".join(map(str, path)))

if __name__ == "__main__":
    main()