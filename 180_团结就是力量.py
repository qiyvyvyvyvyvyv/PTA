"""
常言道：团结就是力量。这里我们定义一个群体是“团结”的，如果这个群体中的任意两个人都是好朋友。并且，我们假定友谊是双向且可传递的，
即：若A和B是朋友、B和C是朋友，则A和C一定是朋友。下面给定一些人与人之间的关系，你的任务是用最少的努力将他们全部团结起来。
首先在第一行给出两个正整数n和m（均不超过10 5），分别为总人数和人与人之间的关系条数。接下来m行，每行描述了两个人之间的关系，格式为：
P1 P2 力量值
其中P1和P2是两个人的编号（所有人从1到n编号），“力量值”是区间[−10 3,10 3]内的一个非零整数，其为正数时，
表示P1和P2是朋友，这个值是他们团结起来的力量；其为负数时，表示P1和P2还没有成为朋友，这个值的绝对值是团结他们所需要付出的力量。
此外，如果我们想要将A和B团结起来，但他们之间的关系并没有给出，则假设团结他们需要付出的力量是个常数10 4。
输出格式：
根据输入的人际关系，所有人可以被划分为几个朋友群。
一个朋友群的“凝聚力”被定义为这个群中所有朋友间最小的力量值。
首先必须在一行中按以下格式输出这些朋友群的信息：G1-S1 G2-S2 …
其中Gi是朋友群的编号，即该群成员的最小编号；Si是该群的凝聚力。
按凝聚力的非递增序输出。当凝聚力并列时，按群规模（即群成员人数）的非递增序输出。
如果还是并列，则按群编号的增序输出。一对数据之间用1个空格分隔，行首尾不得有多余空格。
随后在下一行输出将所有人全部团结起来需要的最小力量值
"""
def find(x, parent):
    if parent[x] != x:
        parent[x] = find(parent[x], parent)
    return parent[x]

def union(x, y, parent, rank):
    root_x = find(x, parent)
    root_y = find(y, parent)
    if root_x != root_y:
        if rank[root_x] > rank[root_y]:
            parent[root_y] = root_x
        elif rank[root_x] < rank[root_y]:
            parent[root_x] = root_y
        else:
            parent[root_y] = root_x
            rank[root_x] += 1

class Edge:
    def __init__(self):
        self.rudu = 0
        self.vs = []
        self.wights = []

def main():
    n, m = map(int, input().split())
    parent = list(range(n + 1))
    rank = [1] * (n + 1)
    max_weight = 10**4
    edges = [Edge() for _ in range(n)]

    for _ in range(m):
        u, v, weight = map(int, input().split())
        u -= 1
        v -= 1
        edges[u].vs.append(v)
        edges[u].wights.append(weight)
        edges[v].rudu += 1
        if weight > 0:
            union(u, v, parent, rank)

    group = {}
    for i in range(n):
        root = find(i, parent)
        if root in group:
            group[root].append(i)
        else:
            group[root] = [i]

    min_group_weight = []
    fu_weights = []
    for i in group:
        group[i] = sorted(group[i])
        min_weight = max_weight

        for u in group[i]:
            for j, w in enumerate(edges[u].wights):
                if 0 < w < min_weight:
                    min_weight = w
                elif w < 0 and edges[u].vs[j] not in group[i]:
                    fu_weights.append((w, u, edges[u].vs[j]))

        if min_weight == max_weight:
            min_weight = 0

        group_id = group[i][0] + 1
        size = len(group[i])
        min_group_weight.append((group_id, min_weight, size))


    min_group_weight.sort(key=lambda x: (-x[1], -x[2], x[0]))

    print(" ".join(
        f"{group_id}-{strength}"
        for group_id, strength, size in min_group_weight
    ))

    fu_weights = sorted(fu_weights, key=lambda x: x[0], reverse=True)
    count = 0
    component_count = len(group)

    for w, u, v in fu_weights:
        if find(u, parent) != find(v, parent):
            union(u, v, parent, rank)
            count += -w
            component_count -= 1

    if component_count > 1:
        count += (component_count - 1) * max_weight

    print(count)

main()
