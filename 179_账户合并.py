"""
在企业邮箱管理系统中，存在一批员工账户记录。
每个账户记录包含两部分信息：一是员工姓名（纯英文字母），
二是该账户绑定的若干邮箱地址（每个账户至少绑定 1 个邮箱）。
由于系统历史操作（如员工跨部门调岗、多角色办公需求），
可能出现同一员工拥有多个账户的情况。系统判定 “同一员工” 的规则为：若两个账户存在至少 1 个共同的邮箱地址，
则这两个账户必定属于同一员工；反之，即使两个账户的姓名相同，也可能属于不同员工（同名情况）。
现在需要对这些账户进行合并处理，合并规则如下：
属于同一员工的所有账户，需合并为一个账户，保留该员工的姓名，并整合所有账户中绑定的邮箱地址（去重）。
合并后的账户中，邮箱地址需按字符 ASCII 顺序（字典序）排列。
最终返回的合并账户列表中，各账户的顺序可以任意，但每个账户的格式需严格遵循 “姓名 + 按序排列的邮箱地址”。
请根据上述需求，完成账户合并的处理
"""
def main():
    n = int(input())
    p = []
    for i in range(n):
        person = list(map(str, input().split()))
        length = len(p)
        if length > 0:
            changed = False
            for l in range(length):
                emails = p[l][1:]
                if any(email in emails for email in person[1:]):
                    for i in range(1, len(person)):
                        if person[i] not in p[l]:
                            p[l].append(person[i])
                    changed = True
                    break
            if not changed:
                p.append(person)
        else:
            p.append(person)
    for l in p:
        name = l[0]
        emails = sorted(l[1:])
        print(name, *emails)

if __name__ == "__main__":
    main()