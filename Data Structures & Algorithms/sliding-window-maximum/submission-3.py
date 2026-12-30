import heapq

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        i = 0
        q = []
        fre = {}
        ans = []
        while i < k:
            if nums[i] not in fre:
                fre[nums[i]] = 0
            heapq.heappush(q, -nums[i])
            fre[nums[i]] += 1
            i += 1

        ans.append(-q[0])
        while i < len(nums):
            fre[nums[i-k]] -= 1
            if nums[i] not in fre:
                fre[nums[i]] = 0
            fre[nums[i]] += 1
            heapq.heappush(q, -nums[i])

            # print(-q[0])
            while fre[-q[0]] == 0:
                heapq.heappop(q)

            ans.append(-q[0])
            i += 1

        return ans
