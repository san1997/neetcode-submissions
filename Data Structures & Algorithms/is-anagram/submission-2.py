class Solution:

    def compare(self, a, b) :
        print(a)

        print(b)
        return a == b
    
    def isAnagram(self, s: str, t: str) -> bool:
        a1 = {}
        a2 = {}

        for c in s:
            if c not in a1:
                a1[c] = 0
            a1[c] += 1

        for c in t:
            if c not in a2:
                a2[c] = 0
            a2[c] += 1

        return self.compare(a1, a2)
