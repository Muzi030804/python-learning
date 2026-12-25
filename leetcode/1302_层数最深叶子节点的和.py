# 给你一棵二叉树的根节点 root ，请你返回 层数最深的叶子节点的和 。
from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def deepestLeavesSum(self, root: TreeNode | None) -> int:
        if not root:
            return 0
        # queue = deque([root])
        # res = 0
        # while queue:
        #     res = 0
        #     size = len(queue)
        #     for i in range(size):
        #         node = queue.popleft()
        #         if node.left:
        #             queue.append(node.left)
        #         if node.right:
        #             queue.append(node.right)
        #         if node.left is None and node.right is None:
        #             res += node.val
        # return res
        res = 0
        max_depth = -1
        def dfs(node:TreeNode, depth:int) -> None:
            nonlocal res, max_depth
            if not node:
                return

            if node.left is None and node.right is None:
                if depth == max_depth:
                    res += node.val
                if depth > max_depth:
                    max_depth = depth
                    res = node.val
            dfs(node.left, depth + 1)
            dfs(node.right, depth + 1)
        dfs(root, 0, 0)
        return res
