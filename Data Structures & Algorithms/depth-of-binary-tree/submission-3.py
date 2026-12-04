# Solution 3: Iterative DFS

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        
        if not root:
            return 0

        # depth = 1
        stack = [[root, 1]]
        res = 0
        while stack:
            [root, d] = stack.pop()

            res = max(res, d)
            if root.left:
                stack.append([root.left, d + 1])

            if root.right:
                stack.append([root.right, d + 1])

        return res


