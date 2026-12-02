# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        p1 = list1
        p2 = list2
        ans = ListNode()
        ans_final = ans

        while p1 and p2:
            if p1.val < p2.val:
                ans.next = p1
                ans = ans.next
                p1 = p1.next
            else:
                ans.next = p2
                ans = ans.next
                p2 = p2.next
        
        while p1:
            ans.next = p1
            ans = ans.next
            p1 = p1.next

        while p2:
            ans.next = p2
            ans = ans.next
            p2 = p2.next
        
        return ans_final.next



        