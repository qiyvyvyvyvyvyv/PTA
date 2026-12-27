"""
在社交网络中，个人或单位（结点）之间通过某些关系（边）联系起来。
他们受到这些关系的影响，这种影响可以理解为网络中相互连接的结点之间蔓延的一种相互作用，可以增强也可以减弱。
而结点根据其所处的位置不同，其在网络中体现的重要性也不尽相同。
“紧密度中心性”是用来衡量一个结点到达其它结点的“快慢”的指标，
即一个有较高中心性的结点比有较低中心性的结点能够更快地（平均意义下）到达网络中的其它结点，
因而在该网络的传播过程中有更重要的价值。在有n个结点的网络中，
结点vi的“紧密度中心性”Cc(vi)数学上定义为v i到其余所有结点v j(j=i)的最短距离d(v i,v i)的平均值的倒数：
"""
from collections import deque

class LGraph:
    def __init__(self, vertices):
        self.vertices = vertices
        self.graph = {i: [] for i in range(1, vertices + 1)}

    def add_edge(self, u, v):
        self.graph[u].append(v)
        self.graph[v].append(u)

def closeness_centrality(graph, start):
    n = graph.vertices
    visited = [False] * (n)

    queue = deque([start])
    distance = [0] * (n)
    visited[start - 1] = True

    while queue:
        current = queue.popleft()
        for neighbor in graph.graph[current]:
            if not visited[neighbor - 1]:
                visited[neighbor - 1] = True
                distance[neighbor - 1] = distance[current - 1] + 1
                queue.append(neighbor)

    if False in visited:
        return 0
    return (n - 1) / sum(distance)

def main():
    n, m = map(int, input().split())
    graph = LGraph(n)

    for _ in range(m):
        u, v = map(int, input().split())
        graph.add_edge(u, v)

    k = int(input())
    nodes = list(map(int, input().split()))

    for node in nodes:
        cc_value = closeness_centrality(graph, node)
        print(f'Cc({node})={cc_value:.2f}')

if __name__ == "__main__":
    main()