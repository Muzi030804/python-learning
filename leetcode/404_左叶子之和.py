"""
给定二叉树的根节点 root ，返回所有左叶子之和。
"""
from typing import Optional
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def sumOfLeftLeaves(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        if root.left is None and root.right is None:
            return 0
        if root.left is None and root.right is not None:
            return self.sumOfLeftLeaves(root.right)
        elif root.left is not None and root.right is None:
            if root.left.left is None and root.left.right is None:
                return root.left.val
            return self.sumOfLeftLeaves(root.left)
        elif root.left.left is None and root.left.right is None:
            return root.left.val + self.sumOfLeftLeaves(root.right)
        else:
            return self.sumOfLeftLeaves(root.left) + self.sumOfLeftLeaves(root.right)