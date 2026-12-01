"""
作为一个勤奋的学生，你在阅读一段英文文章时，是否希望有个程序能自动帮你把没有背过的生词列出来？本题就请你实现这个程序
"""
def main():
    n = int(input())
    known_words = {}
    for _ in range(n):
        word = input()
        known_words[word] = True
    words = input().split()
    unknown_words = {}
    for word in words:
        if word == '#':
            continue
        if word not in known_words:
            unknown_words[word] = True
    for word in unknown_words:
        print(word)

main()