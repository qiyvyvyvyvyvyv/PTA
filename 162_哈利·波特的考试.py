"""
哈利·波特要考试了，他需要你的帮助。这门课学的是用魔咒将一种动物变成另一种动物的本事。
例如将猫变成老鼠的魔咒是haha，将老鼠变成鱼的魔咒是hehe等等
。反方向变化的魔咒就是简单地将原来的魔咒倒过来念，例如ahah可以将老鼠变成猫。
另外，如果想把猫变成鱼，可以通过念一个直接魔咒lalala，也可以将猫变老鼠、老鼠变鱼的魔咒连起来念：hahahehe。
现在哈利·波特的手里有一本教材，里面列出了所有的变形魔咒和能变的动物。
老师允许他自己带一只动物去考场，要考察他把这只动物变成任意一只指定动物的本事。
于是他来问你：带什么动物去可以让最难变的那种动物（即该动物变为哈利·波特自己带去的动物所需要的魔咒最长）需要的魔咒最短？
例如：如果只有猫、鼠、鱼，则显然哈利·波特应该带鼠去，
因为鼠变成另外两种动物都只需要念4个字符；而如果带猫去，则至少需要念6个字符才能把猫变成鱼；同理，带鱼去也不是最好的选择。
"""
kMaxVertex = 500
kMaxNum = float('inf')

class MGraph():
    def __init__(self, n_verts, m_edges, no_edge_value, directed) -> None:
        self.n_verts = n_verts  # 顶点数
        self.m_edges = m_edges  # 边数
        self.dist_matrix = [[no_edge_value for _ in range(n_verts)] for _ in range(n_verts)]  # 邻接矩阵
        self.no_edge_value = no_edge_value  # 表述没有边时的权重值
        self.directed = directed  # true为有向图，false为无向图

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

def FindAnimal(graph):
    INF = graph.no_edge_value
    best_animal = -1
    best_num = 0

    for i in range(graph.n_verts):
        dist = Dijkstra(graph, i)

        # 只要有一个点不可达，就说明不能从这个点出发完成全部遍历
        if all(d < INF for d in dist):
            max_num = max(dist)
            # 用严格小于比较，保证解不唯一时保留编号最小的
            if best_animal == -1 or max_num < best_num:
                best_animal = i
                best_num = max_num

    if best_animal == -1:
        print(0)
    else:
        print(best_animal + 1, best_num)

def Dijkstra(graph, u):
    dist = [graph.no_edge_value] * graph.n_verts
    path = [-1] * graph.n_verts
    visited = [False] * graph.n_verts

    dist[u] = 0
    visited[u] = True

    for i in range(graph.n_verts):
        if graph.dist_matrix[u][i] != graph.no_edge_value:
            dist[i] = graph.dist_matrix[u][i]
            path[i] = u

    for _ in range(graph.n_verts - 1):
        u = -1
        min_dist = graph.no_edge_value

        for j in range(graph.n_verts):
            if not visited[j] and dist[j] < min_dist:
                u = j
                min_dist = dist[j]

        if u == -1:
            break

        visited[u] = True

        for v in range(graph.n_verts):
            if not visited[v] and graph.dist_matrix[u][v] != graph.no_edge_value:
                if dist[u] + graph.dist_matrix[u][v] < dist[v]:
                    dist[v] = dist[u] + graph.dist_matrix[u][v]
                    path[v] = u

    return dist

def BuildGraph():
    n, m = map(int, input().split())
    graph = InitGraph(n, kMaxNum, False)
    for _ in range(m):
        u, v, dist = map(int, input().split())
        InsertEdge(graph, u - 1, v - 1, dist)
    return graph

def main():
    graph = BuildGraph()
    FindAnimal(graph)


main()

