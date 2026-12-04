class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        pairs={
            ')':'(',
            ']':'[',
            '}':'{'
        }
        for l in s:
            if l in pairs.values():
                stack.append(l)
            elif not stack or stack.pop()!=pairs[l]:
                return False
        return not stack
