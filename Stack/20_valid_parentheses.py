class Solution:
    def isValid(self, s: str) -> bool:
        found_opening_brackets = []
        opening_brackets = {'(', '{', '['}
        closing_brackets = {')', '}', ']'}
        combos = {'()', '{}', '[]'}

        for x in s:
            if x in opening_brackets:
                found_opening_brackets.append(x)

            elif x in closing_brackets:
                if not found_opening_brackets:
                    return False

                elif f"{found_opening_brackets.pop()}{x}" not in combos:
                    return False

        if not found_opening_brackets:
            return True

        return False
