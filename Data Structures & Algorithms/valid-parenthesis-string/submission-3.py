class Solution:
    def checkValidString(self, s: str) -> bool:
        parentheses_stack = [ ]
        star_stack = [ ]
        for idx, ch in enumerate(s):
            if ch == '(':
                parentheses_stack.append((ch, idx))
            elif ch == ')':
                if parentheses_stack:
                    # if there is "(" available for ")", then, use it.
                    top_par_ch, top_par_idx = parentheses_stack.pop(-1)
                    if top_par_ch != '(':
                        return False
                else:
                    if star_stack:
                        # if there is no "(" to compensate ")", then, we need help from "*"
                        _, top_star_idx = star_stack.pop(-1)
                        if top_star_idx > idx:
                            return False
                    else:
                        # Case when both star_stack and parentheses_stack are empty.
                        return False
            elif ch == '*':
                star_stack.append((ch, idx))
        # Now, try to balance all outstanding "(" with "*" as long as it is possible
        while parentheses_stack:
            if star_stack:
                par_ch , par_idx = parentheses_stack.pop(-1)
                _, star_idx = star_stack.pop(-1)
                if par_idx < star_idx:
                    pass
                else:
                    return False
            else:
                # Means, there are no "*" to balance "("
                return False
        return True