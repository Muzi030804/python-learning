"""
给你二叉树的根节点 root 和一个表示目标和的整数 targetSum 。
判断该树中是否存在 根节点到叶子节点 的路径，这条路径上所有节点值相加等于目标和 targetSum 。
如果存在，返回 true ；否则，返回 false 。

叶子节点 是指没有子节点的节点。
"""

from collections import deque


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
    def func(self, root: TreeNode | None, targetSum: int) -> bool:
        count = 0
        return self.dfs(root,count,targetSum)

    def dfs(self,root: TreeNode,count:int,target:int) -> bool :
        if root is None:
            return False
        if root.left is None and root.right is None:
            count += root.val
            return count == target
        else:
            count += root.val
            return self.dfs(root.left,count,target) or self.dfs(root.right,count,target)
if __name__ == "__main__":
    nums = [5,4,8,11,None,13,4,7,2,None,None,None,1]

    root = build_tree(nums)

    solution = Solution()
    result = solution.func(root , targetSum = 22)

    print(result)

