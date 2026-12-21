class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = [ ]
        operator_set = set(["+", "-", "*", "/"])
        for token in tokens:
            if token not in operator_set:
                value = int(token)
                stack.append(value)
            else:
                right_operand = stack.pop(-1)
                left_operand = stack.pop(-1)
                value = 0
                if token == '+':
                    value = left_operand + right_operand
                if token == '-':
                    value = left_operand - right_operand
                if token == '*':
                    value = left_operand * right_operand
                if token == '/':
                    value = int(left_operand / right_operand)
                stack.append(value)
        return stack.pop(-1)
        