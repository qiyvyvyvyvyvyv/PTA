"""
给定边类、邻接表类和邻接表图类，本题要求实现邻接表图判断边是否存在、返回顶点v的第一个邻接点、插入边、删除顶点四种操作的对应函数。
"""
class EdgeNode:
    def __init__(self, dest, weight):
        self.dest = dest  # 边的另一端点编号
        self.weight = weight  # 权重
        self.next = None  # 线性表中下一个元素的位置

class HeadNode:
    def __init__(self):
        self.adj = None  # 邻接表头指针
        self.data = None  # 存储顶点信息

def InitGraph(kMaxVertex, directed):
    graph = {  # 用字典作为图的存储结构
        'n_verts': 0,  # 顶点数
        'm_edges': 0,  ## 边数
        'ver_list': [HeadNode() for _ in range(kMaxVertex)],
        # 存储顶点邻接表
        'directed': directed  # True为有向图，False为无向图
    }
    return graph

# 算法7-7: 返回顶点v的第一个邻接顶点
def FirstAdjVert(graph, v):
    if v < 0 or v >= graph['n_verts']:
        return -1
    p = graph['ver_list'][v].adj
    if p is None:
        return -1
    return p.dest

# 算法7-8: 判断边 <u, v> 是否存在
def ExistEdge(graph, u, v):
    if u < 0 or u >= graph['n_verts'] or v < 0 or v >= graph['n_verts']:
        return False
    p = graph['ver_list'][u].adj
    while p is not None:
        if p.dest == v:
            return True
        p = p.next
    return False

# 算法7-9: 插入边（头插法）
def InsertEdge(graph, u, v, weight):
    if u < 0 or u >= graph['n_verts'] or v < 0 or v >= graph['n_verts']:
        return
    if ExistEdge(graph, u, v):
        return
    node = EdgeNode(v, weight)
    node.next = graph['ver_list'][u].adj
    graph['ver_list'][u].adj = node
    graph['m_edges'] += 1
    if not graph['directed']:
        rev = EdgeNode(u, weight)
        rev.next = graph['ver_list'][v].adj
        graph['ver_list'][v].adj = rev


# 算法7-10: 删除顶点v及所有邻接于v的边
def RemoveVert(graph, v):
    if v < 0 or v >= graph['n_verts']:
        print("错误：待删除的顶点不存在。")
        return
    if graph['n_verts'] == 1:
        return
    n = graph['n_verts']
    last_v = n - 1
    count = 0

    # 1. 清空 v 自己的边表
    p = graph['ver_list'][v].adj
    while p is not None:
        p = p.next
        count += 1
    graph['ver_list'][v].adj = None

    # 2. 其他顶点的边表中删掉所有指向 v 的边
    for u in range(n):
        if u == v:
            continue
        pre = None
        p = graph['ver_list'][u].adj
        while p is not None:
            nxt = p.next
            if p.dest == v:
                if pre is None:
                    graph['ver_list'][u].adj = nxt
                else:
                    pre.next = nxt
                count += 1
            else:
                pre = p
            p = nxt

    # 3. 最后一个顶点搬到 v 的位置，原来指向 last_v 的边改指向 v
    if v != last_v:
        for u in range(n):
            if u == v:
                continue
            p = graph['ver_list'][u].adj
            while p is not None:
                if p.dest == last_v:
                    p.dest = v
                p = p.next
        graph['ver_list'][v] = graph['ver_list'][last_v]

    graph['ver_list'][last_v] = HeadNode()

    if not graph['directed']:
        count = count // 2

    graph['m_edges'] -= count
    graph['n_verts'] -= 1

def BuildGraph():
    kMaxVertex = int(input())
    graph = InitGraph(kMaxVertex, True)
    # print('number of vertices and number of edges:')
    n, m = map(int, input().split())  # n:顶点数;m:边数
    # print('vertex information:')
    data = input().split()  # 每个顶点的信息是一行字符串
    for v in range(n):
        graph['ver_list'][v].data = data[v]
        graph['n_verts'] += 1
    # print('edge information:')
    for _ in range(m):
        u, v, weight = map(int, input().split())
        InsertEdge(graph, u, v, weight)
    return graph

def PrintGraph(g):
    print("adjacency matrix:")
    for v in range(g['n_verts']):
        print(f"list[{v}]->", end="")
        p = g['ver_list'][v].adj
        while p is not None:
            print(f"{p.dest}:{p.weight}->", end="")
            p = p.next
        print('end')
    print(f"vex num = {g['n_verts']}, edge num = {g['m_edges']}")

def main():
    graph = BuildGraph()
    PrintGraph(graph)
    u, v = map(int, input().split())
    print(f"Existence of <{u}, {v}> =", ExistEdge(graph, u, v))
    u, v = map(int, input().split())
    print(f"Existence of <{u}, {v}> =", ExistEdge(graph, u, v))
    v = int(input())
    print(f"the first adjacent vertex of {v} = {FirstAdjVert(graph, v)}")
    v = int(input())
    RemoveVert(graph, v)
    for v in range(graph['n_verts']):
        print(graph['ver_list'][v].data, end="")
    print()
    PrintGraph(graph)

main()