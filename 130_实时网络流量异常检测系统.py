"""
你正在设计一个实时网络流量异常检测系统，该系统需要动态监控服务器集群的网络数据包大小，并能够实时识别异常流量。
系统需要处理持续到来的数据包流，并能随时高效地计算当前所有数据包大小的中位数，作为判断流量是否异常的重要指标。
中位数是统计学中用于描述一组数据中心趋势的重要指标，其定义为：将一组数据按照从小到大（或从大到小）的顺序排列后，处于中间位置的数值。
具体规则如下：
若数据个数为奇数，则中位数是排序后位于正中间的那个数，即第(n+1)/2位置的数，n为数据总数。
若数据个数为偶数，则中位数是排序后中间两个数的平均值，即第n/2和第(n/2+1)位置的数的平均数）。
中位数能作为判断流量是否异常的重要指标，是因为它对极端值稳健（不受个别超大 / 超小包干扰，稳定反映多数正常数据包的大小基线），能动态适配流量模式变化（实时更新以贴合当前正常状态，避免静态阈值的局限性），且其突变（如因大量异常包导致快速升降）可直接反映流量分布的异常波动，同时高效计算特性适配实时监控场景，因此成为识别流量异常的可靠基准。
"""
def main():
    n = int(input())
    min_heap = MinHeap(n + 5)
    for _ in range(n):
        do = input()
        if do == "check":
            if min_heap.size == 0:
                print("0.00")
                continue
            if min_heap.size % 2 == 1:
                a_list = []
                for i in range(1, min_heap.size // 2 + 1):
                    a_list.append(min_heap.ExtractMin())
                n_num = min_heap.ExtractMin()
                print(f"{n_num:.2f}")
                a_list.append(n_num)
                for i in range(len(a_list)):
                    min_heap.Insert(a_list[i])
            else:
                a_list = []
                for i in range(1, min_heap.size // 2):
                    a_list.append(min_heap.ExtractMin())
                m1 = min_heap.ExtractMin()
                m2 = min_heap.ExtractMin()
                n_num = (m1 + m2) / 2
                print(f"{n_num:.2f}")
                a_list.append(m1)
                a_list.append(m2)
                for i in range(len(a_list)):
                    min_heap.Insert(a_list[i])
        else :
            do, num = do.split()
            num = int(num)
            min_heap.Insert(num)

class MinHeap:
    def __init__(self, capacity):
        self.data = [0] * (capacity + 1)
        self.size = 0
        self.capacity = capacity

    def ShiftUp(self, i):
        while i > 1 and self.data[i] < self.data[i // 2]:
            self.data[i], self.data[i // 2] = self.data[i // 2], self.data[i]
            i //= 2

    def ShiftDown(self, i):
        while 2 * i <= self.size:
            j = 2 * i
            if j + 1 <= self.size and self.data[j + 1] < self.data[j]:
                j += 1
            if self.data[i] <= self.data[j]:
                break
            self.data[i], self.data[j] = self.data[j], self.data[i]
            i = j

    def Insert(self, value):
        self.size += 1
        self.data[self.size] = value
        self.ShiftUp(self.size)

    def ExtractMin(self):
        if self.size == 0:
            return None
        min_value = self.data[1]
        self.data[1] = self.data[self.size]
        self.size -= 1
        if self.size > 1:
            self.ShiftDown(1)
        return min_value

if __name__ == "__main__":
    main()