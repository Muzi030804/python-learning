"""
给定一个非空二叉树的根节点 root , 以数组的形式返回每一层节点的平均值。与实际答案相差 10-5 以内的答案可以被接受。
"""
from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def averageOfLevels(self, root: TreeNode | None) -> list[float]:
        if root is None:
            return []
        queue = deque([root])
        result = []
        while queue:
            size = len(queue)
            avg = 0
            num_sum = 0
            for _ in range(size):
                node = queue.popleft()
                num_sum += node.val
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            avg += num_sum / size
            result.append(avg)
        return result