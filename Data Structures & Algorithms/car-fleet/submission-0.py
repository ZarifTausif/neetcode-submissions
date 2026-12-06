class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        n=len(position)
        cars=sorted(zip(position,speed),reverse=True)

        stack=[]
        for c in cars:
            time=(target-c[0])/c[1]
            if not stack or time>stack[-1]:
                stack.append(time)
        
        return len(stack)