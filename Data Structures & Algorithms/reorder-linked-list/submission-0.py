# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # prevent single node self-cycles
        if not head.next:
            return 

        # divide list into two cut-off halves
        slow = head
        fast = head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        secondFirstNode = slow.next
        slow.next = None

        # reverse second half of list
        prev = None
        cur = secondFirstNode
        while cur:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
        
        # merge them
        l1 = head
        l2 = prev
        while l1 and l2:
            nxtL1 = l1.next
            nxtL2 = l2.next

            l1.next = l2
            l2.next = nxtL1
            l1 = nxtL1
            l2 = nxtL2