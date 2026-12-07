#dawg why is this so hard
class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n=len(heights)
        stack=[]
        res=0
        for i in range(n):
            if not stack:
                stack.append((i,heights[i]))
                continue
            if stack[-1][1] > heights[i]:    
                while stack and stack[-1][1] > heights[i]:
                    rect=stack.pop()
                    area=rect[1]*(i-rect[0])
                    res=max(res,area)
                stack.append((rect[0],heights[i]))
            else:
                stack.append((i,heights[i]))
        for i in range(len(stack)):
            curr=stack[i]
            height=curr[1]
            area=height*(n-curr[0])
            res=max(res,area)
        return res
            