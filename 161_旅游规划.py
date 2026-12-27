"""
根据一张自驾旅游路线图，你会知道城市间的高速公路长度、以及该公路要收取的过路费。现在需要你写一个程序，
帮助前来咨询的游客找一条出发地和目的地之间的最短路径。如果有若干条路径都是最短的，那么需要输出最便宜的一条路径。
"""
kMaxVertex = 500
kMaxNum = float('inf')

class MGraph:
    def __init__(self, n_verts, m_edges, no_edge_value, directed):
        self.n_verts = n_verts
        self.m_edges = m_edges
        self.dist_matrix = [[no_edge_value for _ in range(n_verts)] for _ in range(n_verts)]
        self.cost_matrix = [[no_edge_value for _ in range(n_verts)] for _ in range(n_verts)]
        self.s = 0
        self.d = 0
        self.no_edge_value = no_edge_value
        self.directed = directed

def InitGraph(kMaxVertex, no_edge_value, directed):
    graph = MGraph(kMaxVertex,0,no_edge_value, directed)
    return graph

def ExistEdge(graph, u, v):
    if u < graph.n_verts and v < graph.n_verts:
        if u != v and graph.dist_matrix[u][v] != graph.no_edge_value:
            return True
    return False

def InsertEdge(graph, u, v, dist, cost):
    if not ExistEdge(graph, u, v):
        graph.dist_matrix[u][v] = dist
        graph.cost_matrix[u][v] = cost
        graph.m_edges += 1
        if not graph.directed:
            graph.dist_matrix[v][u] = dist
            graph.cost_matrix[v][u] = cost

#求从graph->s到graph->d的最短距离，如果多解则选费用最少的
def Dijkstra(graph):
    visited = [False] * graph.n_verts
    visited[graph.s] = True

    dist = [graph.no_edge_value] * graph.n_verts
    cost = [graph.no_edge_value] * graph.n_verts
    dist[graph.s] = 0
    cost[graph.s] = 0
    path = [-1] * graph.n_verts
    for i in range(graph.n_verts):
        if graph.cost_matrix[graph.s][i] != graph.no_edge_value:
            dist[i] = graph.dist_matrix[graph.s][i]
            cost[i] = graph.cost_matrix[graph.s][i]
            path[i] = graph.s

    for i in range(graph.n_verts - 1):
        u = -1
        min_dist = graph.no_edge_value
        min_cost = graph.no_edge_value
        for j in range(graph.n_verts):
            if not visited[j] and dist[j] < min_dist or (dist[j] == min_dist and cost[j] < min_cost):
                u = j
                min_dist = dist[j]
                min_cost = cost[j]

        if u == -1:
            break

        visited[u] = True

        for v in range(graph.n_verts):
            if ExistEdge(graph, u, v):
                if dist[u] + graph.dist_matrix[u][v] < dist[v]:
                    dist[v] = dist[u] + graph.dist_matrix[u][v]
                    cost[v] = cost[u] + graph.cost_matrix[u][v]
                    path[v] = u
                elif dist[u] + graph.dist_matrix[u][v] == dist[v] and cost[u] + graph.cost_matrix[u][v] < cost[v]:
                    cost[v] = cost[u] + graph.cost_matrix[u][v]
                    path[v] = u

    return dist, cost

def BuildGraph():
    n, m, s, d = map(int, input().split())
    graph = InitGraph(n, kMaxNum, False)
    graph.s = s
    graph.d = d
    for _ in range(m):
        u, v, dist, cost = map(int, input().split())
        InsertEdge(graph, u, v, dist, cost)
    return graph

def main():
    graph = BuildGraph() #根据输入创建图
    dist,cost = Dijkstra(graph) #用Dijkstra求解
    print(dist[graph.d], cost[graph.d])


main()