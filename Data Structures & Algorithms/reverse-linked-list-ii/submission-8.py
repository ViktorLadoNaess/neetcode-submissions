# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        dummy = ListNode(0,head)
        before= dummy
        for i in range(left-1):
            before=before.next

        curr = before.next
        start= curr
        prev = None
        for i in range(right-left+1):
            tmp1 = curr.next
            curr.next = prev
            prev = curr
            curr = tmp1
        before.next = prev
        start.next = curr
        return dummy.next         

        
