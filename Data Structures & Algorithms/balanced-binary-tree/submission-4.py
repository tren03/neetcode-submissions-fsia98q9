# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.ans = True

        def rec(root):
            if root is None or self.ans == False:
                return 0
            l_depth = rec(root.left)
            r_depth = rec(root.right)

            if abs(l_depth-r_depth) > 1:
                self.ans = False
            
            return max(l_depth, r_depth) + 1
        
        rec(root)
        return self.ans
            







        