# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        cur = head
        nos = 0

        while cur != None:
            cur = cur.next
            nos += 1
        
        mid = nos//2

        p2 = head
        for i in range(0,mid-1):
            p2 = p2.next
        
        temp = p2.next
        p2.next = None
        p2 = temp
        p1 = head

        # reverse the second half
        prev = None
        cur = p2
        while cur != None:
            temp = cur.next
            cur.next = prev
            prev = cur
            cur = temp
        # prev holds the head 
        p2 = prev


        cur = ListNode()
        ans = cur

        while p1 and p2:
            cur.next = p1
            cur = cur.next
            p1 = p1.next
            cur.next = p2
            p2 = p2.next
            cur = cur.next
        if p2 is not None:
            cur.next = p2
        
        head = ans
        






        

        