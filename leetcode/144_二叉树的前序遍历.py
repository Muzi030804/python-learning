"""给你二叉树的根节点 root ，返回它节点值的 前序 遍历。"""


from typing import Optional, List
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        # 递归
        # answer = []
        # def dfs(root):
        #     if not root:
        #         return
        #     answer.append(root.val)
        #     dfs(root.left)
        #     dfs(root.right)
        #
        #
        # dfs(root)
        # return answer

        # 迭代
        if not root:
            return []

        stack = [root]
        result = []
        while stack:
            node = stack.pop()
            result.append(node.val)
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)
        return result