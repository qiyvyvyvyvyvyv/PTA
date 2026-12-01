"""
给定树类和对应的创建前缀树结点、向前缀树中插入字符串、判断给定字符串是否在前缀树中三个函数，本题要求实现后缀树构建函数
"""
# 算法5-24：构建后缀树BuildSuffixTree(s, k)
class TrieNode:
    def __init__(self, k=26):
        self.data = None
        self.child = [None] * k

def InsertChild(node_ptr, index, child_ptr):
    # 将child_ptr插入为node_ptr的第index个孩子
    node_ptr.child[index] = child_ptr

# 算法5-21：创建前缀树结点 CreateTrieNode(k)
def CreateTrieNode(k):
    node_ptr = TrieNode(k)
    for i in range(k):
        InsertChild(node_ptr, i, None)
    return node_ptr

# 算法5-22：前缀树中插入字符串 Insert(trie, k, s)
def Insert(trie, k, s):
    if not trie:
        trie = CreateTrieNode(k)

    node_ptr = trie
    n = len(s)
    for i in range(n):
        index = ord(s[i]) - ord('a')
        child_ptr = node_ptr.child[index]
        if not child_ptr:
            child_ptr = CreateTrieNode(k)
            InsertChild(node_ptr, index, child_ptr)
        node_ptr = child_ptr
    node_ptr.data = s
    return trie

# 算法5-23：判断给定字符串是否在前缀树中 IsIn(trie, k, s)
def IsIn(trie, k, s):
    node_ptr = trie
    n = len(s)
    found = True
    i = 0
    while node_ptr and i < n:
        index = ord(s[i]) - ord('a')
        node_ptr = node_ptr.child[index]
        i += 1

    if not node_ptr or not node_ptr.data:
        found = False
    return found

def BuildSuffixTree(s, k):
    trie = CreateTrieNode(k)
    for i in range(len(s)):
        Insert(trie, k, s[i:])
    return trie

def main():
    s = input()
    k = 26
    suffix_trie = BuildSuffixTree(s, k)
    n = int(input())
    for i in range(n):
        s = input()
        if IsIn(suffix_trie, k, s) == True:
            print('yes')
        else:
            print('no')

main()