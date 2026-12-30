class Solution:
    def timeTaken(self, piles, speed):
        time = 0
        for p in piles:
            time += math.ceil(p / speed)

        return time

    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = 1000000004

        while (l < r):
            m = (l+r) // 2
            t = self.timeTaken(piles, m)
            print(m, t)
            if t > h:
                l = m+1
            # elif t < h:
            #     r = m-1
            else : r = m

        return r

        