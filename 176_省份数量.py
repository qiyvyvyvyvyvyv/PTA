"""
有 n 个城市。给你一个 n x n 的矩阵 isConnected，其中 isConnected[i][j] = 1 表示第 i 个城市和第 j 个城市直接相连。
省份是一组直接或间接相连的城市。返回省份的总数。
在一个由多个城市组成的区域中，城市之间可能存在直接或间接的连接关系。
我们用一个 n x n 的邻接矩阵 isConnected 来表示这种关系，
其中 isConnected [i][j] = 1 表示第 i 个城市和第 j 个城市直接相连，isConnected [i][j] = 0 则表示两者不直接相连。
具有相连关系的城市属于同一个 “省份”。请编写程序，根据给定的邻接矩阵，计算该区域内省份的总数。
"""
def main():
    n = int(input())
    graph = [list(map(int, input().split())) for _ in range(n)]
    city_num = 0
    visited = [[False] * n for _ in range(n)]
    que = []
    for i in range(n):
        for j in range(n):
            if graph[i][j] == 1 and not visited[i][j]:
                city_num += 1
                que.append(i)
                while que:
                    city = que.pop(0)
                    for k in range(n):
                        if graph[city][k] == 1 and not visited[city][k]:
                            visited[city][k] = True
                            que.append(k)
    print(city_num)

if __name__ == "__main__":
    main()