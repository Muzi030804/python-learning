"""
给你一棵二叉树的根节点 root ，返回树的 最大宽度 。

树的 最大宽度 是所有层中最大的 宽度 。

每一层的 宽度 被定义为该层最左和最右的非空节点（即，两个端点）之间的长度。
将这个二叉树视作与满二叉树结构相同，两端点间会出现一些延伸到这一层的 null 节点，这些 null 节点也计入长度。

题目数据保证答案将会在  32 位 带符号整数范围内。
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def widthOfBinaryTree(self, root: TreeNode | None) -> int:
        dic = {}
        def dfs(node,depth,index):
            if not node:
                return 0
            if depth not in dic:
                dic[depth] = index

            return max(index - dic[depth] + 1,dfs(node.left,depth+1,2*index-1),dfs(node.right,depth+1,index*2))
        res = dfs(root,1,1)
        return res