"""
给你二叉树的根节点 root 和一个整数目标和 targetSum ，找出所有 从根节点到叶子节点 路径总和等于给定目标和的路径。

叶子节点 是指没有子节点的节点。
"""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:
        l = []
        ans = []

        def dfs( root: TreeNode | None,count: int)  :
            if root is None:
                return
            count += root.val
            l.append(root.val)
            if root.left is None and root.right is None:
                if targetSum == count:
                    ans.append(l.copy())
            else:
                dfs(root.left,count)
                dfs(root.right,count)
            l.pop()
        dfs(root,0)
        return ans

