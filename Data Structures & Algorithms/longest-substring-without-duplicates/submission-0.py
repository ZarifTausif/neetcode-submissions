class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        k=0
        seen=set()
        res=0
        for i in range(len(s)):
            while s[i] in seen:
                seen.remove(s[k])
                k+=1
            seen.add(s[i])
            res=max(res,i-k+1)
        return res