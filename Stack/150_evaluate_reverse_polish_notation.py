import math


class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        digits = []
        operators = {'+', '-', '*', '/'}

        operators_and_reduce_functions = {
            '+': lambda x, y: x + y,
            '-': lambda x, y: x - y,
            '*': lambda x, y: x * y,
            '/': lambda x, y: x / y,
        }

        for el in tokens:
            if el not in operators:
                digits.append(int(el))
            else:
                digit_2 = digits.pop()
                digit_1 = digits.pop()
                result = math.trunc(operators_and_reduce_functions[el](digit_1, digit_2))
                digits.append(result)

        return digits[0]



