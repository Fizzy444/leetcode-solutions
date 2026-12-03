# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def pathSum(self, root, target):
        """
        :type root: TreeNode
        :type sum: int
        :rtype: int
        """
        self.numOfPaths = 0
        self.dfs(root, target)
        return self.numOfPaths
    
    def dfs(self, node, target):
        if node is None:
            return 
        self.check(node, target)
        self.dfs(node.left, target)
        self.dfs(node.right, target)
        
    def check(self, node, target):
        if node is None:
            return
        if node.val == target:
            self.numOfPaths += 1
            
        self.check(node.left, target-node.val)
        self.check(node.right, target-node.val)