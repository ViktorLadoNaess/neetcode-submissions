# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        curr = head
        prev = None
        for i in range(left-1):
            prev = curr
            curr = curr.next
        before = prev
        start = curr
        prev= None
        for i in range(right-left+1):
            tmp1 = curr.next
            curr.next = prev
            prev = curr
            curr= tmp1
        if before:
            before.next = prev
        else:
            head = prev
        start. next = curr

        return head