"""
给你一个整数数组 nums ，其中元素已经按 升序 排列，请你将其转换为一棵 平衡 二叉搜索树。
"""
from typing import List


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:
        # def dfs(l:List[int]) -> TreeNode:
        #     length = len(l)
        #     if length == 0:
        #         return None
        #     mid = length // 2
        #     n = l[mid]
        #     nums_left = l[:mid]
        #     nums_right = l[mid+1:]
        #     node = TreeNode(n)
        #     node.left = dfs(nums_left)
        #     node.right = dfs(nums_right)
        #     return node
        # return dfs(nums)
        def dfs(left,right):
            if left > right:
                return None
            mid = (left + right) // 2
            node = TreeNode(nums[mid])
            node.left = dfs(left,mid-1)
            node.right = dfs(mid+1,right)
            return node
        return dfs(0,len(nums)-1)
