"""
给定一个有n个顶点和m条边的无向图，请用深度优先遍历（DFS）和广度优先遍历（BFS）分别列出其所有的连通集。
假设顶点从0到n−1编号。进行搜索时，假设我们总是从编号最小的顶点出发，按编号递增的顺序访问邻接点。
"""
def find_connected_sets(n, m, edges):
    graph = [[] for _ in range(n)]
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)

    dfs_result = []
    bfs_result = []

    visited = [False] * n

    def dfs(v):
        stack = [v]
        while stack:
            v = stack.pop()
            if not visited[v]:
                visited[v] = True
                dfs_result[-1].append(v)
                for u in sorted(graph[v], reverse=True):
                    if not visited[u]:
                        stack.append(u)

    for i in range(n):
        if not visited[i]:
            dfs_result.append([])
            dfs(i)

    def bfs(v):
        queue = [v]
        while queue:
            v = queue.pop(0)
            if not visited[v]:
                visited[v] = True
                bfs_result[-1].append(v)
                for u in sorted(graph[v]):
                    if not visited[u]:
                        queue.append(u)

    visited = [False] * n

    for i in range(n):
        if not visited[i]:
            bfs_result.append([])
            bfs(i)

    return dfs_result, bfs_result

if __name__ == '__main__':
    # 示例输入
    n, m = map(int, input().split())
    edges = [list(map(int, input().split())) for _ in range(m)]

    # 调用函数获取结果
    result_dfs, result_bfs = find_connected_sets(n, m, edges)

    # 输出DFS结果
    for connected_set in result_dfs:
        print("{ " + " ".join(map(str, connected_set)) + " }")

    # 输出BFS结果
    for connected_set in result_bfs:
        print("{ " + " ".join(map(str, connected_set)) + " }")
