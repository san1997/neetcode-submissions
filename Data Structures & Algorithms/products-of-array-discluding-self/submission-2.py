class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pre = []
        suf = []

        last = 1
        for i in range(len(nums)):
            last *= nums[i]
            pre.append(last)

        last = 1
        for i in range(len(nums)-1, -1, -1):
            last *= nums[i]
            suf.append(last)

        suf.reverse()

        ans = [0 for i in range(len(nums))]

        for i in range(len(nums)):
            prev = pre[i-1] if i > 0 else 1
            nex = suf[i+1] if i < len(nums) - 1 else 1

            nums[i] = prev * nex

        return nums
        