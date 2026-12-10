# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        cur1 = list1
        cur2 = list2
        dummyHead = ListNode()
        merge = dummyHead
        while cur1 and cur2:
            nxt1 = cur1.next
            nxt2 = cur2.next
            if cur1.val <= cur2.val:
                merge.next = cur1
                cur1 = nxt1
            else:
                merge.next = cur2
                cur2 = nxt2
            merge = merge.next

        if cur1:
            merge.next = cur1
        elif cur2:
            merge.next = cur2
        
        return dummyHead.next