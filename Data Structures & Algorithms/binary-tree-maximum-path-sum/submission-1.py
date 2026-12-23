# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = float('-inf')

        def gain(root):
            nonlocal res
            if not root:
                return 0
            leftTree = max(0, gain(root.left))
            rightTree = max(0, gain(root.right))
            res = max(res, root.val + leftTree + rightTree)
            return root.val + max(leftTree, rightTree)
        
        gain(root)
        return res




