class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        n=len(piles)
        res=0
        l=1
        r=max(piles)
        if h == n:
            return r
        
        while l<=r:
            m=(l+r)//2

            time=0
            for p in piles:
                time+= -(-p//m)
            
            if time > h:
                l=m+1
            
            else:
                res=m
                r=m-1
        return res
                






        #daisuki<3 
        
