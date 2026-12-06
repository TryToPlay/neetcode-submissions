# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if root:
            queue = []
            queue.append(root)
            level = 0
            while queue:
                for _ in range(len(queue)):
                    delNode = queue.pop(0)
                    left = delNode.left
                    right = delNode.right
                    if left:
                        queue.append(left)
                    if right:
                        queue.append(right)
                level += 1
            return level
        return 0