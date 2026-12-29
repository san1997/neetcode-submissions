class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        i,j = 0,0
        fre = {}
        ans = 0
        while j < len(s):
            if s[j] not in fre:
                fre[s[j]] = 0
            fre[s[j]] += 1

            while (fre[s[j]] > 1):
                fre[s[i]] -= 1
                i += 1

            ans = max(ans, j-i+1)
            j += 1

        return ans
            

        