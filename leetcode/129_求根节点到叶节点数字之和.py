"""
给你一个二叉树的根节点 root ，树中每个节点都存放有一个 0 到 9 之间的数字。
每条从根节点到叶节点的路径都代表一个数字：

例如，从根节点到叶节点的路径 1 -> 2 -> 3 表示数字 123 。
计算从根节点到叶节点生成的 所有数字之和 。

叶节点 是指没有子节点的节点。
"""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def sumNumbers(self, root: TreeNode | None) -> int:
        count = 0
        n = 0
        def dfs(node: TreeNode):
            nonlocal n
            nonlocal count
            if not node:
                return
            n = n*10 + node.val

            if node.left is None and node.right is None:
                count += n
            dfs(node.left)
            dfs(node.right)
            n = n // 10
        dfs(root)
        return count


