"""
给定两个整数数组 preorder 和 inorder ，其中 preorder 是二叉树的先序遍历，
inorder 是同一棵树的中序遍历，请构造二叉树并返回其根节点。
"""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        dic = {val: idx for idx, val in enumerate(inorder)}

        def dfs(pre_l, pre_r, in_l, in_r):
            if pre_l > pre_r:
                return None

            root_val = preorder[pre_l]
            root = TreeNode(root_val)

            mid = dic[root_val]
            left_size = mid - in_l

            root.left = dfs(
                pre_l + 1,
                pre_l + left_size,
                in_l,
                mid - 1
            )

            root.right = dfs(
                pre_l + left_size + 1,
                pre_r,
                mid + 1,
                in_r
            )

            return root

        return dfs(0, len(preorder) - 1, 0, len(inorder) - 1)
