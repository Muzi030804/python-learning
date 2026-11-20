"""
给定一个二叉树的 根节点 root。

请找出该二叉树的 最底层 最左边 节点的值。
"""
from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def findBottomLeftValue(self, root: TreeNode | None) -> int:
        if root is None:
            return -1
        queue = deque([root])
        res = 0
        while queue:
            node = queue.popleft()
            res = node.val
            if node.right:
                queue.append(node.right)
            if node.left:
                queue.append(node.left)
        return res