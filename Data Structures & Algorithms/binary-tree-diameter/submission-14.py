# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        
        cache = {None: 0}
        def max_depth(n):
            if not n:
                return 0
            md = 1 + max(max_depth(n.left), max_depth(n.right))
            cache[n] = md
            return md
        
        res = 0
        def diameter(n):
            nonlocal res
            if not n:
                return
            res = max(cache[n.left]+cache[n.right], res)
            diameter(n.left)
            diameter(n.right)
        
        max_depth(root)
        diameter(root)
        return res
