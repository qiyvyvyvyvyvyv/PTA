"""
人类学研究对于家族很感兴趣，于是研究人员搜集了一些家族的家谱进行研究。
实验中，使用计算机处理家谱。为了实现这个目的，研究人员将家谱转换为文本文件。下面为家谱文本文件的实例
LaoLi
    DaLi
        XiaoMing
        XiaoHong
    ErLi
        MeiMei
家谱文本文件中，每一行包含一个人的名字。第一行中的名字是这个家族最早的祖先。家谱仅包含最早祖先的后代，而他们的丈夫或妻子不出现在家谱中。
每个人的子女比父母多缩进2个空格。以上述家谱文本文件为例，LaoLi是这个家族最早的祖先，
他有两个孩子DaLi和ErLi，DaLi有两个孩子XiaoMing和XiaoHong，ErLi只有一个孩子MeiMei。
在实验中，研究人员还收集了家庭文件，并提取了家谱中有关两个人关系的陈述语句。下面为家谱中关系的陈述语句实例：
LaoLi is the parent of DaLi （老李与大李是父子关系）
DaLi is a sibling of ErLi  （大李与二李是兄弟姊妹关系）
MeiMei is a descendant of DaLi （梅梅是大李的后代）
研究人员需要判断每个陈述语句是真还是假，请编写程序帮助研究人员判断
"""
def main():
    n, m = map(int, input().split())

    parent = {}
    stack = []                      # [(缩进, 名字)]，当前路径
    for _ in range(n):
        line = input()
        name = line.strip()
        indent = len(line) - len(line.lstrip(' '))
        while stack and stack[-1][0] >= indent:   # 弹出兄弟/旁支
            stack.pop()
        parent[name] = stack[-1][1] if stack else None
        stack.append((indent, name))

    def is_ancestor(a, b):          # a 是 b 的祖先？
        cur = parent.get(b)
        while cur is not None:
            if cur == a:
                return True
            cur = parent.get(cur)
        return False

    for _ in range(m):
        line = input()
        x_part, rest = line.split(' is ', 1)
        rel_part, y_part = rest.rsplit(' of ', 1)
        x, y = x_part.strip(), y_part.strip()
        rel = rel_part.strip()

        if rel == 'a child':
            ans = parent.get(x) == y
        elif rel == 'the parent':
            ans = parent.get(y) == x
        elif rel == 'a sibling':
            px = parent.get(x)
            ans = px is not None and px == parent.get(y)
        elif rel == 'a descendant':
            ans = is_ancestor(y, x)
        elif rel == 'an ancestor':
            ans = is_ancestor(x, y)
        else:
            ans = False
        print('True' if ans else 'False')


main()