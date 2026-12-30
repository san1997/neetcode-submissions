class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        ans = [0 for i in range(len(temperatures))]

        for i in range(len(temperatures)-1, -1, -1):
            tmp = temperatures[i]

            while len(stack) and tmp >= stack[-1][0]:
                stack.pop()

            if len(stack) != 0:
                ans[i] = stack[-1][1] - i
            
            stack.append((tmp, i))

        return ans
