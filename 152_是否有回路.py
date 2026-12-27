"""
如果有向图用邻接表表示，试设计算法判断图中是否存在回路。
"""
from collections import defaultdict

class LGraph:
    def __init__(self, vertices):
        self.vertices = vertices
        self.graph = defaultdict(list)

    def add_edge(self, u, v):
        self.graph[u].append(v)

from collections import deque

def is_acyclic(graph):
    n = graph.vertices

    indegree = [0] * n
    for u in range(n):
        for v in graph.graph[u]:
            indegree[v] += 1

    queue = deque(v for v in range(n) if indegree[v] == 0)
    count = 0

    while queue:
        u = queue.popleft()
        count += 1
        for v in graph.graph[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)

    return count == n

if __name__ == '__main__':
    # 示例输入
    vertices, edges = map(int, input().split())
    graph = LGraph(vertices)

    for _ in range(edges):
        u, v = map(int, input().split())
        graph.add_edge(u, v)

    # 调用函数获取结果
    result = is_acyclic(graph)

    # 输出结果
    if result:
        print("Yes")
    else:
        print("No")