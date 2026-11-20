"""
给你一个二叉树的根节点 root ，计算并返回 整个树 的坡度 。

一个树的 节点的坡度 定义即为，该节点左子树的节点之和和右子树节点之和的 差的绝对值 。
如果没有左子树的话，左子树的节点之和为 0 ；没有右子树的话也是一样。空结点的坡度是 0 。

整个树 的坡度就是其所有节点的坡度之和。
"""
from collections import deque
from typing import Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def __init__(self):
        self.count = 0
    def findTilt(self, root: Optional[TreeNode]) -> int:
        self.dfs(root)
        return self.count

    def dfs(self, root: Optional[TreeNode]):
        if not root:
            return 0
        left = self.dfs(root.left)
        right = self.dfs(root.right)
        self.count += abs(left - right)
        return left + right + root.val

