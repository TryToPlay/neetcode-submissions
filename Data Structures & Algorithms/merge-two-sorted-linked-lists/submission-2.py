# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 and list2:
            head = ListNode()
            temp = head
            l1 = list1
            l2 = list2
            while l1 and l2:
                if l1.val < l2.val:
                    temp.val = l1.val
                    l1 = l1.next
                else:
                    temp.val = l2.val
                    l2 = l2.next
                temp.next = ListNode()
                temp = temp.next
            while l1:
                temp.val = l1.val
                l1 = l1.next
                temp.next = ListNode()
                temp = temp.next
            while l2:
                temp.val = l2.val
                l2 = l2.next
                temp.next = ListNode()
                temp = temp.next
            temp = head
            while temp.next and temp.next.next:
                temp = temp.next
            temp.next = None
            return head
        if list1:
            return list1
        if list2:
            return list2