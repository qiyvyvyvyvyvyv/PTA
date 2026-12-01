"""
给定前缀树类，本题要求实现该类的三个方法，分别实现创建前缀树结点、向前缀树中插入字符串、判断给定字符串是否在前缀树中操作
"""
class KaryTreeNode():
    def __init__(self, data=None) -> None:
        self.data = data    # 数据元素
        self.child = []     #  孩子指针数组

# 将child_ptr插入为node_ptr的第index个孩子
def InsertChild(node_ptr, index, child_ptr):
    if len(node_ptr.child) == index and child_ptr == None:
        node_ptr.child.append(None)
    else:
        node_ptr.child[index] = child_ptr

# 算法5-21：创建前缀树结点 CreateTrieNode(k)
def CreateTrieNode(k : int):
    if k == 1:
        node = KaryTreeNode('end')
        node.child = [None] * 26
        return node
    node = KaryTreeNode()
    node.child = [None] * 26
    return node

# 算法5-21 结束

# 算法5-22：前缀树中插入字符串 Insert(trie, k, s)
def Insert(trie : KaryTreeNode, k : int, s : str):
    if trie == None:
        trie = CreateTrieNode(0)
    if len(s) == 0:
        return trie
    if trie.child[ord(s[0]) - ord('a')] == None:
        if len(s) == 1:
            trie.child[ord(s[0]) - ord('a')] = CreateTrieNode(1)
        else:
            trie.child[ord(s[0]) - ord('a')] = CreateTrieNode(0)
    Insert(trie.child[ord(s[0]) - ord('a')], k, s[1:])
    return trie

# 算法5-22 结束

# 算法5-23：判断给定字符串是否在前缀树中 IsIn(trie, k, s)
def IsIn(trie : KaryTreeNode, k : int, s : str) -> bool:
    if len(s) == 0:
        return False
    if len(s) == 1 and trie.child[ord(s[0]) - ord('a')] != None and trie.child[ord(s[0]) - ord('a')].data == 'end':
        return True
    if trie.child[ord(s[0]) - ord('a')] == None:
        return False
    return IsIn(trie.child[ord(s[0]) - ord('a')], k, s[1:])
# 算法5-23 结束

if __name__ == '__main__':
    trie = None
    n = int(input()) # 输入n条用来构建前缀树的字符串
    for i in range(n):
        trie = Insert(trie, 26, input()) # 默认只输入26个小写英文字母
    m = int(input()) # 输入n条检测用的字符串
    for i in range(m):
        if IsIn(trie, 26, input()): print("yes")
        else: print("no")