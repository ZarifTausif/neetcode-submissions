class Solution:
    def minWindow(self, s: str, t: str) -> str:
        res=''
        mp=defaultdict(int)
        for c in t:
            mp[c]+=1
        

        l=0
        mp2=defaultdict(int)
        h=0
        for r in range(len(s)):
            if s[r] in mp:
                mp2[s[r]]+=1
                if mp2[s[r]]==mp[s[r]]:
                    h+=1

            while h==len(mp):
                if len(s[l:r+1])<len(res) or not res:
                    res=s[l:r+1]
                if s[l] in mp:
                    mp2[s[l]]-=1
                    if mp2[s[l]]<mp[s[l]]:
                        h-=1
                
                l+=1
            

                

        return res

        