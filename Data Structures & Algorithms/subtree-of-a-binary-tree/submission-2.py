# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:  
    def isSametree(self, rootA: Optional[TreeNode], rootB: Optional[TreeNode]):
        if rootA is None and rootB is None:
            return True
        elif rootA is None or rootB is None:
            return False
        else:
            return rootA.val == rootB.val and self.isSametree(rootA.left, rootB.left) and self.isSametree(rootA.right, rootB.right)


    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if root is None:
            return False
        elif self.isSametree(root, subRoot):
            return True
        else:
            return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)