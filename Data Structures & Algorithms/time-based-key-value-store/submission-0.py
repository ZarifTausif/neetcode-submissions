class TimeMap:

    def __init__(self):
        self.mp=defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.mp[key].append((value,timestamp))

    def get(self, key: str, timestamp: int) -> str:
        lt=self.mp[key]

        if not lt or timestamp<lt[0][1]:
            return ""
        else:
            l=0
            r=len(lt)-1
            res=""
            while l<=r:
                m=(l+r)//2

                if lt[m][1] > timestamp:
                    r=m-1
                else:
                    res=lt[m][0]
                    l=m+1
            return res


