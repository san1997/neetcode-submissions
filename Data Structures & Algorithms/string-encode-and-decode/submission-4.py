class Solution:

    def encode(self, strs: List[str]) -> str:
        ans = ""

        for s in strs:
            ans += str(len(s)) + '-' + s + '.'

        return ans

    def decode(self, s: str) -> List[str]:
        
        i = 0
        ans = []
        while i < len(s):
            sz = ""
            while s[i] != '-':
                sz += s[i]
                i += 1
            
            sz = int(sz)

            j = 0
            i += 1
            news = ""
            while j < sz:
                news += s[i+j]
                j += 1
            
            ans.append(news)
            i = i+j+1

        return ans
