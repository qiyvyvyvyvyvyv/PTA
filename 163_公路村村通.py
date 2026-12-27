"""
现有村落间道路的统计数据表中，列出了有可能建设成标准公路的若干条道路的成本，求使每个村落都有公路连通所需要的最低成本。
"""
import heapq

def Find(parent, x):
    while x != parent[x]:
        x = parent[x]
    return x

def Union(parent, rank, x, y):
    x_root = Find(parent, x)
    y_root = Find(parent, y)

    if rank[x_root] < rank[y_root]:
        parent[x_root] = y_root
    elif rank[x_root] > rank[y_root]:
        parent[y_root] = x_root
    else:
        parent[y_root] = x_root
        rank[x_root] += 1

def Kruskal(n, edges):
    heap = [(w, u - 1, v - 1) for u, v, w in edges]
    heapq.heapify(heap)  # 代替逐个 heappush，同复杂度更简洁

    parent = [i for i in range(n)]
    rank = [0 for i in range(n)]
    mst = []
    total_cost = 0

    while heap:
        w, u, v = heapq.heappop(heap)
        u_parent = Find(parent, u)
        v_parent = Find(parent, v)
        if u_parent != v_parent:
            Union(parent, rank, u, v)
            mst.append((u, v, w))
            total_cost += w
    if len(mst) == n - 1:
        return total_cost
    else:
        return -1

def main():
    # 读取输入数据
    n, m = map(int, input().split())
    # 读取m行数据，每行包含3个整数
    edges = [list(map(int, input().split())) for _ in range(m)]

    # 计算并输出结果
    result = Kruskal(n, edges)
    print(result)
main()