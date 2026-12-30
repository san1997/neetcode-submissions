class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        profile = []
        for i in range(len(position)):
            time = (target - position[i]) / speed[i]
            profile.append((position[i], time))

        profile = sorted(profile)
        # print(profile)
        i = len(profile) - 1
        count = 0

        while i >= 0:
            minm = profile[i][1]

            while i>= 0 and profile[i][1] <= minm:
                i -= 1

            count += 1

        return count
