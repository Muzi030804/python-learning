"""
给定一个二叉树，找出其最小深度。

最小深度是从根节点到最近叶子节点的最短路径上的节点数量。

说明：叶子节点是指没有子节点的节点。
"""
from collections import deque
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def minDepth(self, root: TreeNode) -> int:
        if root is None:
            return 0
        if root.left is None and root.right is None:
            return 1
        left = self.minDepth(root.left)
        right = self.minDepth(root.right)
        if root.left is not None and root.right is  None:
            return left + 1
        if root.left is  None and root.right is not None:
            return right + 1
        else:
            return min(left, right) + 1




        # if root is None:
        #     return 0
        # queue = deque([root])  # 根节点先入队
        # num = 1
        # while queue:
        #
        #     count = len(queue)
        #     for i in range(count):
        #
        #         node = queue.popleft()  # 取出队首节点
        #
        #         if node.left:
        #             queue.append(node.left)
        #         if node.right:
        #             queue.append(node.right)
        #         if node.left is None and node.right is None:
        #             return num
        #     num += 1



