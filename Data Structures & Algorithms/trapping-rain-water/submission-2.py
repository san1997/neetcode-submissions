class Solution:
    def trap(self, height: List[int]) -> int:
        left = [0 for i in range(len(height))]
        right = [0 for i in range(len(height))]

        for i in range(len(height)):
            left[i] = max(height[i], left[i-1] if i>0 else 0)

        for i in range(len(height)-1, -1, -1):
            right[i] = max(height[i], right[i+1] if i < len(height)-1 else 0)

        ans = 0
        for i in range(len(height)):
            h = min(left[i], right[i])

            ans += max(0, h - height[i])

        return ans