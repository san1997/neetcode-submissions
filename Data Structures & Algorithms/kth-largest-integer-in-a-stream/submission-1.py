import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.q = []
        self.size = k

        for n in nums:
            heapq.heappush(self.q, n)

            if len(self.q) > self.size:
                heapq.heappop(self.q)

    def add(self, val: int) -> int:
        heapq.heappush(self.q, val)

        if len(self.q) > self.size:
            heapq.heappop(self.q)

        return self.q[0]
