class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        for ind, s in enumerate(stones):
            stones[ind] = -s
        heapq.heapify(stones)

        while stones:
            if len(stones) == 1:
                return -stones[0]
            
            a = -heapq.heappop(stones)
            b = -heapq.heappop(stones)
            if a == b:
                continue
            else:
                bigger = a
                smaller = b
                if b > a:
                    bigger = b
                    smaller = a
                new_weight = bigger - smaller
                heapq.heappush(stones, -new_weight)

        return 0

