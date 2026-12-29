class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        map = {}

        for i in range(len(numbers)):
            num = numbers[i]
            t = target - num

            if t in map:
                return [map[t]+1, i+1]
            
            map[num] = i
        