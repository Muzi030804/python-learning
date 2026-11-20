"""
给你一个二叉树的根节点 root ， 检查它是否轴对称。
"""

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

    def f(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        if p is None and q is None:
            return True
        elif p is None and q is not None or q is None and p is not  None:
            return False
        elif p.val != q.val:
            return False
        return self.f(p.left,q.right) and self.f(p.right,q.left)
    def func(self, root: TreeNode | None) -> bool:
        return self.f(root,root)
