"""
给你一棵二叉搜索树的 root ，请你 按中序遍历 将其重新排列为一棵递增顺序搜索树，使树中最左边的节点成为树的根节点，
并且每个节点没有左子节点，只有一个右子节点。
"""

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def increasingBST(self, root: TreeNode | None) -> TreeNode | None:
        if root is None:
            return None
        # nums = []
        # def dfs(node: TreeNode):
        #     if not node:
        #         return
        #     dfs(node.left)
        #     nums.append(node.val)
        #     dfs(node.right)
        # dfs(root)
        #
        # prev = TreeNode(nums[0])
        # res = prev
        # for i in range(1,len(nums)):
        #     cur = TreeNode(nums[i])
        #     prev.right = cur
        #     prev = cur
        # return res
        dummy = TreeNode(0)
        pre = dummy
        def dfs(node: TreeNode):
            nonlocal pre
            if node is None:
                return
            dfs(node.left)
            node.left = None
            pre.right = node
            pre = node
            dfs(node.right)
        dfs(root)
        return dummy.right

