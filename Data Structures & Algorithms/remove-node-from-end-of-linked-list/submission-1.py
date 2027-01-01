# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # use dummy node to handle edge case of removing the head
        dummy = ListNode()
        dummy.next = head
        slow = dummy
        fast = head
        
        # maintain a start gap of n
        count = 1
        while count < n:
            fast = fast.next
            count += 1

        # go to end with gap of n
        while fast.next:
            slow = slow.next
            fast = fast.next

        slow.next = slow.next.next
        return dummy.next