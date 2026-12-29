class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        nums = list(set(nums))
        nums = sorted(nums)

        i = 0
        ans = 0
        while i < len(nums):
            j = i
            while j+1 < len(nums) and nums[j+1] == nums[j]+1:
                j+=1
            print(i, j)
            ans = max(ans, j-i+1)
            i = j+1

        
        return ans
