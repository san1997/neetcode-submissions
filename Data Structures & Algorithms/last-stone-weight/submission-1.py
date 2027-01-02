import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        q = []

        for stone in stones:
            heapq.heappush(q, -stone)

        while len(q) > 1:
            last = -heapq.heappop(q)
            slast = -heapq.heappop(q)
            # print(last, slast)
            if last > slast:
                heapq.heappush(q, -(last - slast))

        if len(q) == 0:
            return 0

        return -heapq.heappop(q)
        