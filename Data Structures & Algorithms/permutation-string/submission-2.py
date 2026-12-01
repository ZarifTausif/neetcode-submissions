class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        mp=defaultdict(int)
        for l in s1:
            mp[l]+=1
        mp2=defaultdict(int)
        windowLen=len(s1)
        for right in range(windowLen-1,len(s2)):
            window=s2[right-windowLen+1:right+1]
            for l in window:
                mp2[l]+=1
            if mp2==mp:
                return True
            mp2=defaultdict(int)
        return False