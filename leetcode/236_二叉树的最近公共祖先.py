"""
给定一个二叉树, 找到该树中两个指定节点的最近公共祖先。

百度百科中最近公共祖先的定义为：“对于有根树 T 的两个节点 p、q，最近公共祖先表示为一个节点 x，
满足 x 是 p、q 的祖先且 x 的深度尽可能大（一个节点也可以是它自己的祖先）。”
"""

class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        road1 = []
        road2 = []
        def dfs(node: 'TreeNode',ans:list,n:TreeNode)->bool:
            if  node is None:
                return False
            ans.append(node)
            if node.val == n.val:
                return True
            if dfs(node.left,ans,n) or dfs(node.right,ans,n):
                return True
            ans.pop()
            return False
        dfs(root,road1,p)
        dfs(root,road2,q)
        for i in range(min(len(road1),len(road2))):
            if road1[i] != road2[i]:
                return road1[i-1]
        if len(road1) > len(road2):
            return road2[-1]
        else:
            return road1[-1]

