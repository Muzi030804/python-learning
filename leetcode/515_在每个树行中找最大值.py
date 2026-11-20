"""
给定一棵二叉树的根节点 root ，请找出该二叉树中每一层的最大值。
"""
from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def largestValues(self, root: TreeNode | None) -> list[int]:
        if not root:
            return []
        queue = deque([root])
        res = []
        while queue:
            max_num = -float('inf')
            for _ in range(len(queue)):
                node = queue.popleft()
                max_num = max(max_num, node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            res.append(max_num)
        return res