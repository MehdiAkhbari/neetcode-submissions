# Write DFS to calculate the height for each node. Height of null node is 0, and height of each other node is 1 + max(height(node.left), height(node.right))
# The diameter of each node is the the height of its left node plus its right node
# diameter can't be calculated recursively, but height can. So, we write the dfs to calcualte heights. But, we add a variable self.res which calculates the diameter up to each node. We need self.res instead of res to access it inside the nested function.
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.res = 0
        def dfs(cur):
            if not cur:
                return 0

            self.res = max(self.res, dfs(cur.left) + dfs(cur.right))
            return 1 + max(dfs(cur.left), dfs(cur.right))

        dfs(root)
        return self.res


    
