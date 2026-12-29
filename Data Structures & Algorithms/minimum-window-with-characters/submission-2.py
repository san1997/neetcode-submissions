class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s): return ""

        mapt = {}
        for c in t:
            if c not in mapt:
                mapt[c] = 0
            mapt[c] += 1

        maps = {}
        matches = 0
        i,j =0,0
        ansi, ansj = 0, 100005

        while j < len(s):
            if s[j] not in maps:
                maps[s[j]] = 0
            maps[s[j]] += 1

            if s[j] in mapt and maps[s[j]] == mapt[s[j]]:
                matches += 1

            while matches == len(mapt):
                # print(i, j)
                if j-i < ansj - ansi:
                    ansj = j
                    ansi = i

                if s[i] in mapt and (maps[s[i]] == mapt[s[i]]):
                    matches -= 1
                maps[s[i]] -= 1
                i+= 1
            j += 1

        ans = ""
        # print('final', ansi, ansj)

        if ansj == 100005:
            return ""
            
        for ind in range(ansi, ansj+1, 1):
            ans += s[ind]

        return ans
            
