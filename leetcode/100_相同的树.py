"""
给你两棵二叉树的根节点 p 和 q ，编写一个函数来检验这两棵树是否相同。

如果两个树在结构上相同，并且节点具有相同的值，则认为它们是相同的。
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
    def func(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        if p is None and q is None:
            return True

        if p is None or q is  None :
            return False
        if p.val != q.val:
            return False

        return self.func(p.left,q.left) and self.func(p.right,q.right)




if __name__ == "__main__":
    nums = [1,2,3,4]
    nums2 = [1,2,3]
    root = build_tree(nums)
    root2 = build_tree(nums2)
    solution = Solution()
    result = solution.func(root, root2)

    print(result)  # 3