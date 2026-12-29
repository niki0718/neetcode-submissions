# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        p1 = head
        p2 = head
        while p2 and p2.next:
            p1 = p1.next
            p2 = p2.next.next
        new = p1.next
        p1.next = None
        prev = None 
        curr = new
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        new = prev
        first = head
        while new:
            temp1 = first.next
            temp2 = new.next
            first.next = new
            new.next = temp1
            first = temp1
            new = temp2