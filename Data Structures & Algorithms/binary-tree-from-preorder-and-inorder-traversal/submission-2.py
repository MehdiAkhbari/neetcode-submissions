# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        

        self.hashmap = {}
        for i in range(len(inorder)):
            self.hashmap(inorder[i]) = i


        def dfs(preorder, inorder):
            if not preorder or not inorder:
                return None

            root = TreeNode(val=preorder[0])
            mid = self.hashmap(preorder[0]) #inorder.index(preorder[0])
            root.left = dfs(preorder[1 : mid + 1], inorder[0 : mid])
            root.right = dfs(preorder[mid + 1 :  ], inorder[mid + 1 :  ])
            return root

        return dfs(preorder, inorder)


            