# DFS: Start from top node, if each root is within left and right values (initially -inf and +inf), check its childs. They need to be within limits as well. Left node has to be between -inf to root.val and right one between node.val and +inf. 

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        

        def dfs(root, left, right):
            if not root:
                return True
            if left < root.val < right:
                return dfs(root.right, root.val, right) and dfs(root.left, left, root.val)
            else: 
                return False



        return dfs(root, -1000000001, 1000000001)