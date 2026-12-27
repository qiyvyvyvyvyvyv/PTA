"""
有一幅以 m x n 的整数矩阵表示的图像 image ，其中 image[i][j] 表示该图像的像素值。
另给出三个整数 sr、sc 和 newColor。需要从像素 image[sr][sc] 开始对图像进行 “上色” 操作：
记录初始像素 image[sr][sc] 的颜色（记为 originalColor）；
将初始像素及其所有上下左右相连（即仅通过水平或垂直方向相邻）且像素值等于 originalColor 的像素，全部修改为 newColor；
"""
def main():
    m, n = map(int, input().split())
    image = [list(map(int, input().split())) for _ in range(m)]
    sr, sc, newColor = map(int, input().split())
    if image[sr][sc] == newColor:
        for row in image:
            print(' '.join(map(str, row)))
        return
    queue = [(sr, sc)]
    originalColor = image[sr][sc]
    image[sr][sc] = newColor
    while queue:
        x, y = queue.pop(0)
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < m and 0 <= ny < n and image[nx][ny] == originalColor:
                image[nx][ny] = newColor
                queue.append((nx, ny))
    for row in image:
        print(' '.join(map(str, row)))

if __name__ == "__main__":
    main()