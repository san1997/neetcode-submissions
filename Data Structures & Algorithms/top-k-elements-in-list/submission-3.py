import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        fre = {}
        for num in nums:
            if num not in fre:
                fre[num] = 0
            fre[num] += 1
        
        q = []
        ans = []
        for key,val in fre.items():
            heapq.heappush(q, (val, key))

            if len(q) > k:
                heapq.heappop(q)

        while len(q):
            fre, val = heapq.heappop(q)
            ans.append(val)

        return ans
