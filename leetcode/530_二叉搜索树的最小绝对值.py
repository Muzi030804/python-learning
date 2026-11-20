"""
给你一个二叉搜索树的根节点 root ，返回 树中任意两不同节点值之间的最小差值 。

差值是一个正数，其数值等于两值之差的绝对值。
"""
from typing import Optional
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        min_diff = float('inf')
        prev = None
        def dfs(node: TreeNode):
            nonlocal min_diff,prev
            if node is None:
                return
            dfs(node.left)
            if prev is not None:
                min_diff = min(min_diff, abs(node.val - prev.val))

            prev = node
            dfs(node.right)
        dfs(root)
        return min_diff


