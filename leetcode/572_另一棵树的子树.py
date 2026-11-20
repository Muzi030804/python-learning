"""
给你两棵二叉树 root 和 subRoot 。检验 root 中是否包含和 subRoot 具有相同结构和节点值的子树。如果存在，返回 true ；否则，返回 false 。

二叉树 tree 的一棵子树包括 tree 的某个节点和这个节点的所有后代节点。tree 也可以看做它自身的一棵子树。
"""
from typing import Optional
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def dfs(node:TreeNode,sub:TreeNode):
            if node is None and sub is None:
                return True
            if node is None and sub is not None or node is not None and sub is None or node.val != sub.val:
                return False
            return dfs(node.left,sub.left) and dfs(node.right,sub.right)
        if dfs(root,subRoot):
            return True
        if root is None:
            return False
        return self.isSubtree(root.left,subRoot) or self.isSubtree(root.right,subRoot)
