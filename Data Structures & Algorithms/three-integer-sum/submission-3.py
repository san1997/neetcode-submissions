class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)

        ans = []
        i = 0
        print(nums)
        while i < len(nums) - 2:
            j=i+1
            k = len(nums)-1
            # print('start ', i, j, k)
            while j < k:
                if nums[j] + nums[k] + nums[i] > 0:
                    k -= 1
                elif nums[j] + nums[k] + nums[i] < 0:
                    j += 1
                else:
                    ans.append([nums[i], nums[j], nums[k]])
                    while j+1 < len(nums) and nums[j+1] == nums[j]:
                        j += 1
                    # while k-1 >= 0 and nums[k-1] == nums[k]:
                    #     k -= 1
                    j += 1
                    # k -= 1
            # print(i, j,k)
            while i+1 < len(nums) and nums[i+1] == nums[i]:
                i += 1

            i += 1
        
        return ans


        