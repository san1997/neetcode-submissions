import heapq

class Solution:
    def getMaxm(self, fre):
        maxm = 0
        for k,v in fre.items():
            maxm = max(maxm, v)
        return maxm


    def characterReplacement(self, s: str, k: int) -> int:
        if k >= len(s):
            return len(s)

        ans = 0
        i,j = 0,0
        fre = {}
        maxm = 0
        while j < len(s):
            if s[j] not in fre:
                fre[s[j]] = 0

            fre[s[j]] += 1

            maxm = self.getMaxm(fre)
            sz = j-i+1

            while sz - maxm > k:
                fre[s[i]] -= 1
                i += 1
                sz = j-i+1
                maxm = self.getMaxm(fre)

            ans = max(ans, j-i+1)
            j += 1
        
        return ans


            
        