# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.ans = 0

        def rec(root):
            if root is None:
                return 0
            l_depth = rec(root.left)
            r_depth = rec(root.right)

            self.ans = max(self.ans, l_depth+r_depth)
            return max(l_depth, r_depth) + 1

        rec(root)
        return self.ans

        