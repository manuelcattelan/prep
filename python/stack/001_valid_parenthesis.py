class Solution:
    def isValid(self, s: str) -> bool:
        parenthesis_stack = []
        parenthesis_match = {")": "(", "]": "[", "}": "{"}

        for parenthesis in s:
            if parenthesis in parenthesis_match:
                if not parenthesis_stack:
                    return False

                if parenthesis_stack.pop() != parenthesis_match[parenthesis]:
                    return False
            else:
                parenthesis_stack.append(parenthesis)

        return not parenthesis_stack
