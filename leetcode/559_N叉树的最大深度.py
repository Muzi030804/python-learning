"""
给定一个 N 叉树，找到其最大深度。

最大深度是指从根节点到最远叶子节点的最长路径上的节点总数。

N 叉树输入按层序遍历序列化表示，每组子节点由空值分隔（请参见示例）。
"""
from collections import deque
from typing import List, Optional
class Node:
    def __init__(self, val: Optional[int] = None, children: Optional[List['Node']] = None):
        self.val = val
        self.children = children

class Solution:
    def maxDepth(self, root: 'Node') -> int:
        # max_depth = 0
        # if not root:
        #     return 0
        # queue = deque([root])
        # while queue:
        #     size = len(queue)
        #     for _ in range(size):
        #         node = queue.popleft()
        #         queue.extend(node.children)
        #     max_depth += 1
        # return max_depth
        if not root:
            return 0
        return 1 + max(
            (self.maxDepth(child) for child in root.children),default=0
        )