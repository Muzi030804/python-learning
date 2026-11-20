"""
给你一棵根为 root 的二叉树，请你返回二叉树中好节点的数目。

「好节点」X 定义为：从根到该节点 X 所经过的节点中，没有任何节点的值大于 X 的值。
"""
from typing import Optional
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def goodNodes(self, root: Optional[TreeNode]) -> int:
        count = 0
        def dfs(node:TreeNode, val):
            nonlocal count
            if not node:
                return
            if node.val >= val:
                count += 1
                val = node.val
            dfs(node.left,val)
            dfs(node.right,val)
        dfs(root,float('-inf'))
        return count
