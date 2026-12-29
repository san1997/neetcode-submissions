class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        map1 = {}
        for c in s1:
            if c not in map1:
                map1[c] = 0
            map1[c] += 1

        j = 0
        i = 0
        map2 = {}
        while j < len(s1):
            if s2[j] not in map2:
                map2[s2[j]] = 0
            map2[s2[j]] += 1
            j += 1
            if map1 == map2: return True

        while (j < len(s2)):
            if s2[j] not in map2:
                map2[s2[j]] = 0
            map2[s2[j]] += 1
            map2[s2[i]] -= 1

            if map2[s2[i]] == 0:
                del map2[s2[i]]

            i += 1
            j += 1
            # print(map2)
            if map1 == map2: return True

        return False


