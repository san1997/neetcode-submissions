class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map = {}

        for s in strs:
            tmp = deepcopy(s)
            tmp = "".join(sorted(tmp))
            # print(tmp, s)
            if tmp not in map:
                map[tmp] = []
            map[tmp].append(s)

        ans = []

        for k,v in map.items():
            ans.append(v)

        return ans
