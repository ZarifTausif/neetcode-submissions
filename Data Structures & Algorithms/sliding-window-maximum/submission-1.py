class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res=[]
        d=deque()
        j=0

        for i in range(len(nums)):
            while d and nums[d[-1]] < nums[i]:
                d.pop()
            d.append(i)
            if j>d[0]:
                d.popleft()
            if (i+1) >=k:
                res.append(nums[d[0]])
                j+=1
        return res
