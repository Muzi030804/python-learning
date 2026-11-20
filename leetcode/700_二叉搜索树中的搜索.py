"""
给定二叉搜索树（BST）的根节点 root 和一个整数值 val。

你需要在 BST 中找到节点值等于 val 的节点。 返回以该节点为根的子树。 如果节点不存在，则返回 null 。
"""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def searchBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        # if root is None:
        #     return None
        # if root.val == val:
        #     return root
        # if root.val < val:
        #     return self.searchBST(root.right,val)
        # if root.val > val:
        #     return self.searchBST(root.left,val)
        while root is not None:
            if root.val == val:
                return root
            if root.val > val:
                root = root.left
            elif root.val < val:
                root = root.right
        return None