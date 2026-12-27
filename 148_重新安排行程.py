"""
给定一个包含n条航线的列表routes，其中routes[i]=[from i,to i]表示一条从from i到to i的单向航线。
要求从JFK（肯尼迪国际机场） 出发，设计一条行程路线，满足以下条件：
行程必须以 JFK 为起点；所有航线必须被使用恰好一次（每条航线既不能重复使用，也不能遗漏）；
若存在多条满足条件的行程，需返回字典序最小的行程。
字典序最小的定义：对于两个行程列表A和B，从第一个元素开始逐位比较，当出现第一个不相同的元素时，元素字典序较小的列表整体更小。
例如，["JFK", "LGA", ...]比["JFK", "LGB", ...]更小，因为"LGA"的字典序小于"LGB"。
题目保证至少存在一条有效的行程。
"""
import heapq

global paths
paths = []

def main():
    n = int(input())
    routes = {}
    for i in range(n):
        from_i, to_i = input().split()
        if from_i in routes:
            routes[from_i].append(to_i)
        else:
            routes[from_i] = [to_i]

    for i in routes:
        heapq.heapify(routes[i])

    GetPath(routes, "JFK")
    paths.reverse()

    for i in paths:
        if i == paths[-1]:
            print(i)
        else:
            print(i, end=" ")

def GetPath(routes, a):
    while a in routes and routes[a]:
        b = heapq.heappop(routes[a])
        GetPath(routes, b)
    paths.append(a)


if __name__ == "__main__":
    main()