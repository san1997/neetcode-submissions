class Solution:
    def find(self, nums, l, r, target):
        while l <= r:
            m = (l+r) // 2
            if nums[m] == target:
                return m
            elif nums[m] > target:
                r = m-1
            else:
                l = m+1
        return -1

    def search(self, nums: List[int], target: int) -> int:
        l,r = 0, len(nums)-1

        while l < r:
            m = (l+r) // 2
            if nums[m] > nums[r]:
                l = m+1
            else:
                r = m
        
        a1 = self.find(nums, 0, l-1, target)
        a2 = self.find(nums, l, len(nums)-1, target)

        if a1 == -1 and a2 == -1:
            return -1

        return a2 if a1 == -1 else a1