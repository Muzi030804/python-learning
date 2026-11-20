"""
给你一个二叉树的根节点 root。

按 任意顺序 ，返回所有 从根节点到叶子节点 的路径。

叶子节点 是指没有子节点的节点。
"""
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def binaryTreePaths(self, root: TreeNode | None) -> list[str]:
        ans = []
        s = ''
        return self.fun(root,s,ans)
    def fun (self, root: TreeNode,s:str,ans:list[str]) -> list[str]:
        if root is None:
            return ans
        if root.left is None and root.right is None:
            s = s + str(root.val)
            ans.append(s)
            return ans
        s = s + str(root.val) + '->'
        self.fun(root.left,s,ans)
        self.fun(root.right,s,ans)
        return ans

