# BFS solution

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        que = deque([root])

        while que:
            for i in range(len(que)):
                root = que.popleft()
                if (root.val <= q.val and root.val >= p.val) or (root.val >= q.val and root.val <= p.val):
                    return root

                if root.left:
                    que.append(root.left)

                if root.right:
                    que.append(root.right)

        # return root



            