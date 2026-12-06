# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        if root:
            left: TreeNode | None
            right: TreeNode | None
            queue: list[TreeNode] = []
            queue.append(root)
            while queue:
                for _ in range(len(queue)):
                    delNode: TreeNode = queue.pop(0)
                    delNode.left, delNode.right = delNode.right, delNode.left
                    left = delNode.left
                    right = delNode.right
                    if left:
                        queue.append(left)
                    if right:
                        queue.append(right)
            return root    