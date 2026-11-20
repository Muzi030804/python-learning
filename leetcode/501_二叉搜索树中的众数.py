"""
给你一个含重复值的二叉搜索树（BST）的根节点 root ，找出并返回 BST 中的所有 众数（即，出现频率最高的元素）。

如果树中有不止一个众数，可以按 任意顺序 返回。

假定 BST 满足如下定义：

结点左子树中所含节点的值 小于等于 当前节点的值
结点右子树中所含节点的值 大于等于 当前节点的值
左子树和右子树都是二叉搜索树
"""



class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def findMode(self, root: TreeNode | None) -> list[int]:
        if root is None:
            return []
        max_count = 0
        count = 0
        pre = None
        ans = []
        def dfs (node: TreeNode):
            if node is None:
                return
            nonlocal max_count, count, pre

            dfs(node.left)

            if pre == node.val:
                count += 1
            else:
                count = 1
            pre = node.val

            if count > max_count:
                max_count = count
                ans.clear()
                ans.append(node.val)
            elif count == max_count:
                ans.append(node.val)

            dfs(node.right)
        dfs(root)
        return ans




