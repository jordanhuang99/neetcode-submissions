# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def checkTree(node1, node2):
            if not node1 and not node2:
                return True
            if node1 and not node2 or not node1 and node2:
                return False
            if node1.val != node2.val:
                return False
            
            return checkTree(node1.left, node2.left) and checkTree(node1.right, node2.right)
        
        if not root:
            return checkTree(root, subRoot)    
    
        return checkTree(root, subRoot) or self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)