"""
电信诈骗是社会毒瘤，本题请你编写程序实现一个较为简单的算法，从大量的通话记录中自动筛查出诈骗团伙嫌疑人。
一个通话者被判定有诈骗嫌疑，如果其每天给不同的人至少拨出k个短通话，而这些人中回电话的却不超过20%。
并且，如果两个嫌疑人互相有通话，就判定他们属于同一个团伙。这里“短通话”的意思是，总通话时长不超过5分钟(≤5)。
k是诈骗判定的短通话数量阈值，n是不同的电话号码的数量，m是通话记录的条数。
records是当天的通话记录，每行格式为：“呼出者 接收者 时长”。其中“呼出者”和“接收者”都是通话者的编号，
从1到n编号；“时长”是通话的时间长度，以分钟为单位，一天内不超过1440分钟。
"""
class Solution:
    def __init__(self):
        self.dachu = {}
        self.daru = {}

def find_suspects_and_groups(k, n, m, records):
    graph = [Solution() for _ in range(n + 1)]
    for record in records:
        caller, receiver, duration = record
        if receiver - 1 not in graph[caller - 1].dachu:
            graph[caller - 1].dachu[receiver - 1] = duration
        else:
            graph[caller - 1].dachu[receiver - 1] += duration
        if caller - 1 not in graph[receiver - 1].daru:
            graph[receiver - 1].daru[caller - 1] = duration
        else:
            graph[receiver - 1].daru[caller - 1] += duration

    results = []

    for i in range(0, n):
        num = 0
        num2 = 0
        for caller, duration in graph[i].dachu.items():
            if duration <= 5:
                num += 1
            if caller in graph[i].daru and graph[i].daru[caller] + duration <= 5:
                num2 += 1
        if num > k and num2 <= 0.2 * num:
            is_appended = False
            for receiver in graph[i].daru.keys():
                if receiver in graph[i].dachu.keys():
                    for result in results:
                        if receiver + 1 in result:
                            result.append(i + 1)
                            is_appended = True
                            break
            if not is_appended:
                results.append([i + 1])

    return results

if __name__ == '__main__':
    # 示例输入
    k, n, m = map(int, input().split())
    records = [list(map(int, input().split())) for _ in range(m)]

    # 调用函数获取结果
    result = find_suspects_and_groups(k, n, m, records)

    # 输出结果
    for group in result:
        print(" ".join(map(str, group)))

    # 如果没有嫌疑人，输出"None"
    if not result:
        print("None")