"""
某智能物流公司正在为其配送无人机开发路径规划系统。在一个城市配送区域内，
有 n 个重要的配送站点（编号为 0 到 n-1），这些站点之间通过无人机航线网络相互连接，
形成一个连通的飞行网络。每个站点都储存着特定类型的紧急医疗物资，必须全部收集完毕。
配送网络用邻接表 graph 表示，其中 graph[i] 包含与站点 i 直接相连的所有站点列表。
无人机需要设计一条最优路径来访问所有站点，收集全部物资。由于是紧急配送任务，无人机可以从任意站点开始执行任务，
也可以在任意站点结束。为了应对突发情况和网络拥堵，无人机允许重复访问已经去过的站点和使用相同的航线。
作为物流系统的算法工程师，你需要计算出访问所有站点所需的最短飞行距离（以经过的航线段数计算），
以确保紧急物资能够在最短时间内全部收集完毕。这个优化算法将直接影响紧急救援的效率和成本控制。
"""
import sys
from collections import deque


def BFS(graph, n):
    que = deque()
    seen = set()

    # 可以从任意结点出发，每个单结点状态的距离都是 0
    for start in range(n):
        mark = [False] * n
        mark[start] = True
        que.append((start, mark, 0))
        seen.add((start, tuple(mark)))

    while que:
        start, mark, steps = que.popleft()

        # mark 中全部是 True，说明所有结点都访问过了
        if False not in mark:
            return steps

        # 不管是访问过的结点还是没访问过的结点，都允许走过去
        for i in graph[start]:
            new_mark = mark.copy()
            new_mark[i] = True
            new_steps = steps + 1

            # 去重的是完整状态：（当前结点，访问情况）
            state = (i, tuple(new_mark))
            if state not in seen:
                seen.add(state)
                que.append((i, new_mark, new_steps))

    return -1

def main():
    lines = sys.stdin.buffer.read().splitlines()
    n = int(lines[0])

    graph = []
    for i in range(n):
        if i + 1 < len(lines):
            graph.append(list(map(int, lines[i + 1].split())))
        else:
            graph.append([])  # 处理 n = 1 时没有邻接点的情况

    steps = BFS(graph, n)
    print(steps)

if __name__ == "__main__":
    main()