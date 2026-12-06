class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack=[]
        res=[0]*len(temperatures)

        for i,n in enumerate(temperatures):
            while stack and n > temperatures[stack[-1]]:
                d=stack.pop()
                res[d]=i-d
            stack.append(i)
        return res
