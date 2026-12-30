class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        right = [-1 for i in range(len(heights))]
        left = [-1 for i in range(len(heights))]

        stack = []
        stack.append((-1, len(heights)))
        for i in range(len(heights)-1, -1, -1):
            while len(stack) > 0 and heights[i] <= stack[-1][0]:
                stack.pop()

            right[i] = stack[-1][1]
            stack.append((heights[i], i))

        stack = [(-1, -1)]
        for i in range(len(heights)):
            while heights[i] <= stack[-1][0]:
                stack.pop()

            left[i] = stack[-1][1]
            stack.append((heights[i], i))

        ans = 0
        for i in range(len(heights)):
            area = (right[i] - left[i] - 1) * heights[i]
            ans = max(ans, area)

        return ans
