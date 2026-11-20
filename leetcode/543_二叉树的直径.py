"""
给你一棵二叉树的根节点，返回该树的 直径 。

二叉树的 直径 是指树中任意两个节点之间最长路径的 长度 。这条路径可能经过也可能不经过根节点 root 。

两节点之间路径的 长度 由它们之间边数表示。
"""
from typing import Optional
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        max_h = 0
        def height(node: Optional[TreeNode]) -> int:
            nonlocal max_h
            if not node:
                return 0
            left = height(node.left)
            right = height(node.right)
            max_h = max(max_h, left + right)
            h = max(left, right) + 1
            return h
        if not root:
            return 0
        height(root)
        return max_h



