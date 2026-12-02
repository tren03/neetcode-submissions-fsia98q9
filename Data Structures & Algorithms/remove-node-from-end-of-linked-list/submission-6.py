# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        nos = 0
        cur = head
        while cur != None:
            cur = cur.next
            nos += 1
        print(nos)
        from_start = nos - n
        print(from_start)

        cur = head
        prev = None
        for i in range(from_start):
            prev = cur
            cur = cur.next
        
        if prev is None:
            return head.next
        
        temp = cur.next
        prev.next = temp
        return head
        
        