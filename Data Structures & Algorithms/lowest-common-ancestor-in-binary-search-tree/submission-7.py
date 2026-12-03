# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        big = 0
        small = 0
        if p.val > q.val:
            big = p.val
            small = q.val
        else:
            small = p.val
            big = q.val

        def rec(root):
            if root is None:
                return root
            cur = root.val
            if small <= cur and big >= cur:
                return root
            if cur < small and cur < big:
                return rec(root.right)
            else:
                return rec(root.left)
        
        return rec(root)
            
            
            

        