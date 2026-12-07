#dawg why is this so hard
class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n=len(heights)
        stack=[]
        res=0
        
        for i in range(n):
            start=i   
            while stack and stack[-1][1] > heights[i]:
                index,height=stack.pop()
                area=height*(i-index)
                res=max(res,area)
                start=index
            stack.append((start,heights[i]))

        for index,height in stack:
            area=height*(n-index)
            res=max(res,area)
        return res
            