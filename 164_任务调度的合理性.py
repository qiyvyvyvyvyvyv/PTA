"""
假定一个工程项目由一组子任务构成，子任务之间有的可以并行执行，
有的必须在完成了其它一些子任务后才能执行。
“任务调度”包括一组子任务、以及每个子任务可以执行所依赖的子任务集。
比如完成一个专业的所有课程学习和毕业设计可以看成一个本科生要完成的一项工程，
各门课程可以看成是子任务。有些课程可以同时开设，比如英语和C程序设计，
它们没有必须先修哪门的约束；有些课程则不可以同时开设，因为它们有先后的依赖关系，
比如C程序设计和数据结构两门课，必须先学习前者。
但是需要注意的是，对一组子任务，并不是任意的任务调度都是一个可行的方案。
比如方案中存在“子任务a依赖于子任务b，子任务b依赖于子任务c，子任务c又依赖于子任务a”，
那么这三个任务哪个都不能先执行，这就是一个不可行的方案。你现在的工作是写程序判定任何一个给定的任务调度是否可行。
"""
from queue import Queue as Queue  # 导入Queue类

class LGraph:
    def __init__(self, n_verts):
        self.n_verts = n_verts
        self.ver_list = [Vertex(i) for i in range(n_verts)]

class Vertex:
    def __init__(self, index):
        self.index = index
        self.in_degree = 0
        self.adj = []

def BuildGraph():
    # 读入输入建立图
    kMaxV = 100  # 假设最大顶点数为100
    graph = LGraph(kMaxV + 1)
    n = int(input())  # 任务数量
    graph.n_verts = n
    for v in range(1, n + 1):  # 顶点编号
        dependencies = list(map(int, input().split()))  # 读入依赖关系数据
        graph.ver_list[v].in_degree = dependencies[0]  # 依赖关系数量
        for u in dependencies[1:]:  # 遍历依赖关系中的每个前驱顶点
            graph.ver_list[u].adj.append(v)  # 将依赖关系添加到有向图中，注意顶点编号从1开始

    # 方便测试，把
    # for v in range(n):  # 对每个顶点
    #    k = int(input())
    #    # v依赖的顶点数量就是v的入度
    #    graph.ver_list[v].in_degree = k
    #    for _ in range(k):
    #        u = int(input()) - 1  # 读入前驱顶点
    #        graph.ver_list[u].adj.append(v)  # 注意图中顶点编号从0开始
    return graph

def TopSort(graph):
    q = Queue()

    visited = [False] * graph.n_verts
    for i in range(graph.n_verts):
        if graph.ver_list[i].in_degree == 0:
            q.put(i)

    while not q.empty():
        u = q.get()
        visited[u - 1] = True
        adj = graph.ver_list[u].adj
        for v in adj:
            graph.ver_list[v].in_degree -= 1
            if graph.ver_list[v].in_degree == 0:
                q.put(v)

    if False in visited:
        return 0
    else:
        return 1

def main():
    graph = BuildGraph()
    print(TopSort(graph))


main()