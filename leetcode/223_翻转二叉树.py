#给你一棵二叉树的根节点 root ，翻转这棵二叉树，并返回其根节点。

from collections import deque
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def build_tree(nums):
    if not nums or nums[0] is None:
        return None

    root = TreeNode(nums[0])
    queue = deque([root])
    i = 1

    while queue and i < len(nums):
        node = queue.popleft()

        # 创建左子节点
        if i < len(nums) and nums[i] is not None:
            node.left = TreeNode(nums[i])
            queue.append(node.left)
        i += 1

        # 创建右子节点
        if i < len(nums) and nums[i] is not None:
            node.right = TreeNode(nums[i])
            queue.append(node.right)
        i += 1

    return root

class Solution:
    def func(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if root is None:
            return None
        root.left, root.right = root.right, root.left
        self.func(root.left)
        self.func(root.right)
        return root


if __name__ == "__main__":
    nums = [3, 9, 20, None, None, 15, 7]

    root = build_tree(nums)
    solution = Solution()
    result = solution.func(root)

    print(result)  # 3