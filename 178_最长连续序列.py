"""
某生物科技公司正在开发新一代基因测序质量控制系统。
在DNA测序过程中，由于技术限制和样本质量问题，基因片段往往会以无序的方式被检测出来，
形成一个包含各种基因位点编号的未排序数据集 nums。
每个基因位点都有一个唯一的整数编号，
完整的基因功能区域通常由连续编号的位点组成（如编号为 100, 101, 102, 103 的连续位点可能控制某个重要的生物学功能）。
然而，这些位点在原始检测数据中的出现顺序是随机的，不反映它们在基因组中的实际位置关系。
作为生物信息学算法工程师，你需要开发一个高效的算法来识别测序数据中最长的连续基因功能区域。
由于现代基因测序会产生海量数据，算法必须具备 O(n) 的时间复杂度才能满足实时分析的需求。
找到的最长连续序列长度将作为该基因样本完整性的重要指标。
"""
def main():
    n = int(input())
    l = list(map(int, input().split()))
    nums = {}
    for i in range(n):
        nums[l[i]] = 1
    max_len = 0
    for num in nums:
        if num - 1 not in nums:
            cur_num = num
            cur_len = 1
            while cur_num + 1 in nums:
                cur_num += 1
                cur_len += 1
            max_len = max(max_len, cur_len)
    print(max_len)

if __name__ == "__main__":
    main()