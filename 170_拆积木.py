"""
给定一个由带编号的积木搭成的长方体。其中每块积木的厚度都一样，由若干个单位边长的相邻方块组成（相邻是指两个方块有一面重合）。
现在要求将这个长方体中的积木一块一块拆掉。每块积木只能从顶端取出，并且取出时不能移动还在长方体中的其它积木。
请你给出一个拆积木的顺序。当然这种顺序可能是不唯一的，我们规定当有多种选择时，总是取出编号最小的那个。
"""
import heapq

class Node:
    def __init__(self):
        self.in_degree = 0
        self.out_degree = 0
        self.out = []

def main():
    n, m = map(int, input().split())
    blocks = []
    graph = {}
    for i in range(n):
        l = list(map(int, input().split()))
        blocks.append(l)
        for i in l:
            if i not in graph:
                graph[i] = Node()

    for i in range(1, n):
        for j in range(m):
            if (graph[blocks[i - 1][j]] != graph[blocks[i][j]]
                    and blocks[i][j] not in graph[blocks[i - 1][j]].out):
                graph[blocks[i][j]].in_degree += 1
                graph[blocks[i - 1][j]].out_degree += 1
                graph[blocks[i - 1][j]].out.append(blocks[i][j])

    q = []
    for i in graph:
        if graph[i].in_degree == 0:
            heapq.heappush(q, i)

    res = TopSort(graph, q)
    if len(res) == len(graph):
        print(" ".join(map(str, res)))
    else:
        print(" ".join(map(str, res)) + " Impossible")

def TopSort(graph, q):
    res = []
    while q:
        v = heapq.heappop(q)
        res.append(v)
        for i in graph[v].out:
            graph[i].in_degree -= 1
            if graph[i].in_degree == 0:
                heapq.heappush(q, i)
    return res

main()