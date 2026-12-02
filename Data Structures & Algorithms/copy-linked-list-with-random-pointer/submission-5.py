"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        cache = {}
        ans = Node(0)
        cur_old = head
        cur_new = ans

        while cur_old != None:
            # we need to create new node that mimics old node
            # check cache or create
            new = None
            new = cache.get(cur_old)
            if new is None:
                new = Node(cur_old.val)
            cache[cur_old] = new
            
            new_rand = None
            if cur_old.random != None:
                new_rand = cache.get(cur_old.random)
                if new_rand is None:
                    new_rand = Node(cur_old.random.val)
            
            new.random = new_rand
            cache[cur_old.random] = new_rand
            cur_new.next = new
            cur_new = cur_new.next
            cur_old = cur_old.next

        return ans.next








        