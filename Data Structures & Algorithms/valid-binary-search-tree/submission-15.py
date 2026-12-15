# BFS Solution

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        q = deque([[root, float("-inf"), float("inf")]])

        
        while q:
            for i in range(len(q)):
                [root, left, right] = q.popleft()
                # root = q.popleft()

                # left = q.popleft()
                # print(left)
                # right = q.popleft()

                if not left < root.val < right :
                    return False
                if root.right:
                    q.append([root.right, root.val, right])
                if root.left:
                    q.append([root.left, left, root.val])

        
        return True
        
