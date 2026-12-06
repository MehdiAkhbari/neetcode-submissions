# This example is better to understand the question:
# Input: tokens = ["10","6","9","3","+","-11","","/","","17","+","5","+"]
# Output: 22
# Explanation: ((10 * (6 / ((9 + 3) * -11))) + 17) + 5
# = ((10 * (6 / (12 * -11))) + 17) + 5
# = ((10 * (6 / -132)) + 17) + 5
# = ((10 * 0) + 17) + 5
# = (0 + 17) + 5
# = 17 + 5
# = 22

# You add numbers to the stack until you reach an operator, then apply that operator to the last two elements of the stack and add the resulting number to the end of the stack. You do it until you reach to the end of the stack.
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        i = 0
        for i in range(len(tokens)):

            if tokens[i] not in ("-","+", "*", "/"):
                stack.append(int(tokens[i]))
            else:
                num2 = stack.pop()
                num1 = stack.pop()
                if tokens[i] == '+':
                    ans = num1 + num2
                elif tokens[i] == '-':
                    ans = num1 - num2
                elif tokens[i] == '*':
                    ans = num1 * num2
                if tokens[i] == '/':
                    if num1 * num2 < 0:
                        ans = - (abs(num1) // abs(num2)) 
                    else:
                        ans = abs(num1 // num2)  
                stack.append(ans)

        return stack[0]
            

