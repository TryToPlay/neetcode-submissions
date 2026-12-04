# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        tr: list[int] = []
        for head in lists:
            self.traverse(head, tr)
        tr.sort()
        return self.construct(tr)
    
    def traverse(self, node: ListNode | None, traversal: list[int]) -> None:
        if not node:
            return None
        traversal.append(node.val)
        self.traverse(node.next, traversal)
    
    def construct(self, values: list[int]) -> ListNode:
        temp: ListNode = None
        node: ListNode = None
        for value in values[::-1]:
            node = ListNode(value)
            node.next = temp
            temp = node
        return node