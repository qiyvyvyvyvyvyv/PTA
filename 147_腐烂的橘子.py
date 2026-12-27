"""
某生鲜配送中心的冷藏仓库发生了意外事故，部分区域的制冷系统出现了故障。仓库被划分为 m x n 个存储区域的网格，每个区域的状态如下：
    0 代表空单元格；
    1 代表新鲜橘子；
    2 代表腐烂的橘子。
每分钟，腐烂橘子周围（上下左右四个方向上）的新鲜橘子都会腐烂。
返回直到单元格中没有新鲜橘子为止所必须经过的最小分钟数。如果某些新鲜橘子永远无法腐烂，则返回 -1。
"""
from collections import deque

def main():
    m, n = map(int, input().split())
    index = []
    grid = []
    for i in range(m):
        l = list(map(int, input().split()))
        for j in range(n):
            if l[j] == 2:
                index.append([i, j])
        grid.append(l)


    time = 0
    que = deque(index)
    index = [(1,0), (-1,0), (0,1), (0,-1)]
    while que:
        for _ in range(len(que)):
            x, y = que.popleft()
            for dx, dy in index:
                nx, ny = x + dx, y + dy
                if 0 <= nx < m and 0 <= ny < n and grid[nx][ny] == 1:
                    grid[nx][ny] = 2
                    que.append([nx, ny])
        time += 1

    for i in range(m):
        for j in range(n):
            if grid[i][j] == 1:
                print(-1)
                return
    if time == 0:
        print(0)
    else:
        print(time - 1)


if __name__ == "__main__":
    main()