class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        for val in nums:
            num = abs(val)
            if nums[num-1] < 0: return num
            nums[num-1] *= -1