import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        ans = []
        q = []

        for i in range(len(points)):
            [x, y] = points[i]
            dis = math.sqrt(x*x + y*y)

            heapq.heappush(q, (dis, i))

        while len(ans) < k:
            dis, ind = heapq.heappop(q)

            ans.append(points[ind])

        return ans

