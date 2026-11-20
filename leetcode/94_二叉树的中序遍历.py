"""给定一个二叉树的根节点 root ，返回 它的 中序 遍历 。"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        # 递归
        # answer = []
        # def dfs(node: TreeNode):
        #     if not node:
        #         return
        #
        #     dfs(node.left)
        #     answer.append(node.val)
        #     dfs(node.right)
        # dfs(root)
        # return answer

        # 迭代
        stack = []
        answer = []
        while root:
            stack.append(root)
            root = root.left
        while stack:
            node = stack.pop()
            answer.append(node.val)
            cur = node.right
            while cur:
                stack.append(cur)
                cur = cur.left
        return answer


