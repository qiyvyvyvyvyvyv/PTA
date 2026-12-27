"""
在本学期的课程学习中，你需要完成 numCourses 门课程的学习，这些课程分别用整数 0 到 numCourses - 1 进行标识。
部分课程之间存在先修关系：若要学习某门课程，必须先完成其指定的先修课程。
先修关系由数组 prerequisites 给出，其中 prerequisites[i] = [a i,b i] 表示：学习课程 a i之前，
必须已经完成课程 b i的学习。例如，[0, 1] 意味着在学习课程 0 前，必须先完成课程 1。
请你判断：在给定的课程总数和先修关系下，是否存在一种学习顺序，使得所有课程都能被完成？若存在，输出 true；若不存在，输出 false。
"""


def main():
    numCourses, p = map(int, input().split())
    if numCourses == 0 or numCourses == 1:
        print("true")
        return
    if p == 0 and numCourses > 0:
        print("true")
        return
    prerequisites = [[] for _ in range(numCourses)]
    indeg = [0] * numCourses

    for _ in range(p):
        a, b = map(int, input().split())
        prerequisites[a].append(b)
        indeg[b] += 1

    for i in range(numCourses):
        idx = -1
        for j in indeg:
            if j == 0:
                idx = i
                break
        if idx == -1:
            print("false")
            return
        else:
            indeg[idx] = -1
            for neighbor in prerequisites[idx]:
                indeg[neighbor] -= 1
    print("true")


if __name__ == "__main__":
    main()