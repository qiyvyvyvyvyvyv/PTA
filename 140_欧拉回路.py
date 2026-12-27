"""
给定回路类和邻接表图类以及克隆获得原图副本的类方法，本题要求实现邻接表图的从给定点出发获得一条回路、求自身欧拉回路的对应函数。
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
    graph = {
        'n_verts': 0,  # 顶点数
        'm_edges': 0,  ## 边数
        'ver_list': [HeadNode() for _ in range(kMaxVertex)],  # 存储顶点邻接表
        'directed': directed  # true为有向图，false为无向图
    }
    return graph

class EulerNode:
    def __init__(self, ver, next_node):
        self.ver = ver  # 顶点编号
        self.next = next_node  # 线性表中下一个元素的索引

class CircPtrNode:
    def __init__(self, first, last):
        self.first = first  # 回路首结点对象索引
        self.last = last  # 回路尾结点对象索引

# 算法7-8: 判断边是否存在  ExistEdge(graph, u, v)
def ExistEdge(graph, u, v):
    p = graph['ver_list'][u].adj
    while p is not None and p.dest != v:
        p = p.next
    return p is not None

# 算法7-9: 向图中插入边 InsertEdge(graph, u,v,weight)
def InsertEdge(graph, u, v, weight=1):
    if not ExistEdge(graph, u, v):
        p = EdgeNode(v, weight)
        p.next = graph['ver_list'][u].adj
        graph['ver_list'][u].adj = p
        graph['m_edges'] += 1
        if not graph['directed']:
            p = EdgeNode(u, weight)
            p.next = graph['ver_list'][v].adj
            graph['ver_list'][v].adj = p

def RemoveEdge(graph, u, v):
    p = graph['ver_list'][u].adj
    success = False
    if p is None:
        print("error:no edge exists")
    elif p.dest == v:  # 删除第1个结点
        graph['ver_list'][u].adj = p.next
        graph['m_edges'] -= 1
        success = True
    else:
        while p.next is not None and p.next.dest != v:
            p = p.next
        if p.next is not None:  # 删除v结点
            deleted = p.next
            p.next = deleted.next
            graph['m_edges'] -= 1
            success = True
        else:
            print("error:no edge exists")
    if not graph['directed'] and success == True:
        # 无向图已经成功删除了<u,v>，还需要删除<v,u>
        p = graph['ver_list'][v].adj
        if p.dest == u:
            graph['ver_list'][v].adj = p.next
        else:
            while p.next is not None and p.next.dest != u:
                p = p.next
            deleted = p.next
            p.next = deleted.next

def Clone(graph):  # 克隆原图的副本
    tmp_graph = InitGraph(graph['n_verts'], graph['directed'])  # 创建空的副本图
    tmp_graph['n_verts'] = graph['n_verts']
    tmp_graph['m_edges'] = graph['m_edges']
    for v in range(tmp_graph['n_verts']):
        p = graph['ver_list'][v].adj
        tmp_graph['ver_list'][v].adj = EdgeNode(None, None)  # 方便起见创建临时空头结点
        tp = tmp_graph['ver_list'][v].adj
        while p is not None:
            tp.next = EdgeNode(p.dest, None)
            p = p.next
            tp = tp.next
        tp.next = None
        tp = tmp_graph['ver_list'][v].adj
        tmp_graph['ver_list'][v].adj = tp.next  # 删除临时空头结点
    return tmp_graph

# 算法7-17：从给定点出发获得一条回路 GetCircuit(graph, start)
def GetCircuit(graph, start):
    if graph['ver_list'][start].adj is None:
        return None
    first = EulerNode(start, None)
    last = first
    head = start
    cur = start
    while True:
        p = graph['ver_list'][cur].adj
        if p is None:
            return None
        nxt = p.dest
        RemoveEdge(graph, cur, nxt)
        node = EulerNode(nxt, None)
        last.next = node
        last = node
        cur = nxt
        if cur == head:
            break
    return CircPtrNode(first, last)


# 算法7-18：求欧拉回路 EulerCircle(graph)
def EulerCircle(graph):
    if graph['m_edges'] == 0:
        # 无边图：约定返回只含一个顶点的平凡回路，裁判程序会打印 "0"
        if graph['n_verts'] == 0:
            return None
        node = EulerNode(0, None)
        return CircPtrNode(node, node)
    tmp = Clone(graph)

    main_circuit = None
    for v in range(tmp['n_verts']):
        if tmp['ver_list'][v].adj is not None:
            main_circuit = GetCircuit(tmp, v)
            break
    if main_circuit is None:
        return None

    changed = True
    while changed and tmp['m_edges'] > 0:
        changed = False
        cp = main_circuit.first
        while cp is not None:
            w = cp.ver
            if tmp['ver_list'][w].adj is not None:
                follow = cp.next
                sub = GetCircuit(tmp, w)
                if sub is None:
                    return None
                cp.next = sub.first.next
                sub.last.next = follow
                changed = True
            cp = cp.next

    if tmp['m_edges'] != 0:
        return None
    return main_circuit

def BuildGraph():
    kMaxVertex = int(input())
    graph = InitGraph(kMaxVertex, False)
    n = int(input())  # n:顶点数;m:边数
    m = int(input())
    graph['n_verts'] = n
    for _ in range(m):
        u, v = map(int, input().split()[:2])
        InsertEdge(graph, u, v)
    return graph


def main():
    graph = BuildGraph()
    circuit = EulerCircle(graph)
    if circuit is not None:
        cp = circuit.first
        while cp != circuit.last:
            print(f"{cp.ver}->", end="")
            cp = cp.next
        print(cp.ver)
    else:
        print("No Euler circuit.")


main()