# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True
        
        balanced = True

        def dfs(root: Optional[TreeNode]):
            nonlocal balanced

            if not root:
                return -1
            
            heightLeft = dfs(root.left)
            heightRight = dfs(root.right)
            height = max(heightLeft, heightRight) + 1

            if (abs(dfs(root.left)-dfs(root.right)) > 1):
                balanced = False

            return height

        dfs(root)
        return balanced
        
        #O(n) time
        #O(height) space