"""
给定二叉树的根节点 root，找出存在于 不同 节点 A 和 B 之间的最大值 V，其中 V = |A.val - B.val|，
且 A 是 B 的祖先。

（如果 A 的任何子节点之一为 B，或者 A 的任何子节点是 B 的祖先，那么我们认为 A 是 B 的祖先）
"""
from typing import List
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def maxAncestorDiff(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
        max_diff = 0
        def dfs(node:TreeNode,max_val,min_val):
            nonlocal max_diff
            if node is None:
                return 0
            if node.val > max_val:
                max_val = node.val
            elif node.val < min_val:
                min_val = node.val
            if node.left is None and node.right is None:
                max_diff = max(max_diff,max_val-min_val)
            dfs(node.left,max_val,min_val)
            dfs(node.right,max_val,min_val)
        dfs(root,root.val,root.val)
        return max_diff




