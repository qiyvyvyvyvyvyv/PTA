"""
很多游戏都有打怪升级的环节，玩家需要打败一系列怪兽去赢取成就和徽章。
这里我们考虑一种简单的打怪升级游戏，游戏规则是，给定有 n 个堡垒的地图，堡垒之间有道路相连，
每条道路上有一只怪兽把守。怪兽本身有能量，手里的武器有价值。打败怪兽需要的能量等于怪兽本身的能量，
而怪兽一旦被打败，武器就归玩家所有 —— 当然缴获的武器价值越高，玩家就越开心。
你的任务有两件：
帮助玩家确定一个最合算的空降位置，即空降到地图中的某个堡垒，
使得玩家从这个空降点出发，到攻下最难攻克（即耗费能量最多）的那个堡垒所需要的能量最小；
从这个空降点出发，帮助玩家找到攻克任意一个其想要攻克的堡垒的最省能量的路径。
如果这种路径不唯一，则选择沿途缴获武器总价值最高的解，题目保证这种解是唯一的。
"""
import sys
import heapq
from array import array


def main():
    inp = sys.stdin.buffer
    n, m = map(int, inp.readline().split())

    # 使用 array 节省内存
    to = [array('H') for _ in range(n)]
    cost = [array('B') for _ in range(n)]
    gain = [array('B') for _ in range(n)]

    for _ in range(m):
        a, b, energy, value = map(int, inp.readline().split())
        a -= 1
        b -= 1

        # 无向图，两个方向都要存
        to[a].append(b)
        cost[a].append(energy)
        gain[a].append(value)

        to[b].append(a)
        cost[b].append(energy)
        gain[b].append(value)

    rest = list(map(int, inp.read().split()))
    k = rest[0]
    targets = [x - 1 for x in rest[1:1 + k]]

    INF = 10 ** 30
    heappop = heapq.heappop
    heappush = heapq.heappush

    def shortest_energy(src):
        """从 src 出发，只按能量求最短路"""
        dist = [INF] * n
        dist[src] = 0
        heap = [(0, src)]

        while heap:
            d, u = heappop(heap)

            if d != dist[u]:
                continue

            for v, w in zip(to[u], cost[u]):
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd, v))

        return dist

    # 每个堡垒都调用一次 Dijkstra，求最合算的空降点
    best_ecc = INF
    center = 0

    for start in range(n):
        dist = shortest_energy(start)
        ecc = max(dist)

        # 编号从小到大遍历，只有严格更小才更新，
        # 所以并列时自然保留编号较小的空降点
        if ecc < best_ecc:
            best_ecc = ecc
            center = start

    # 从最优空降点出发，重新跑一次带武器价值的 Dijkstra
    dist = [INF] * n
    best_value = [-1] * n
    parent = [-1] * n

    dist[center] = 0
    best_value[center] = 0

    # 堆元素：(总能量, -武器总价值, 当前堡垒)
    heap = [(0, 0, center)]

    while heap:
        d, neg_value, u = heappop(heap)
        cur_value = -neg_value

        if d != dist[u] or cur_value != best_value[u]:
            continue

        for v, w, val in zip(to[u], cost[u], gain[u]):
            nd = d + w
            nv = cur_value + val

            # 优先能量少；能量相等时优先价值高
            if nd < dist[v] or (
                nd == dist[v] and nv > best_value[v]
            ):
                dist[v] = nd
                best_value[v] = nv
                parent[v] = u
                heappush(heap, (nd, -nv, v))

    # 输出结果
    out = [str(center + 1)]

    for target in targets:
        path = []
        x = target

        while x != -1:
            path.append(str(x + 1))
            x = parent[x]

        path.reverse()

        out.append("->".join(path))
        out.append(f"{dist[target]} {best_value[target]}")

    sys.stdout.write("\n".join(out))

if __name__ == "__main__":
    main()