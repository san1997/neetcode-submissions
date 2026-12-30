class Solution:
    def cal(self, a, b, op):
        if op == '+':
            return a+b
        elif op == '-':
            return a-b
        elif op == '*':
            return a*b
        else:
            sign = 1 if a*b > 0 else -1
            return sign * (abs(a)//abs(b))


    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for s in tokens:
            if s == '+' or s == '-' or s == '*' or s == '/':
                last = stack[-1]
                stack.pop()
                slast = stack[-1]
                stack.pop()

                val = self.cal(slast, last, s)
                stack.append(val)

            else:
                stack.append(int(s))

            # print(stack)
            
        return stack[-1]