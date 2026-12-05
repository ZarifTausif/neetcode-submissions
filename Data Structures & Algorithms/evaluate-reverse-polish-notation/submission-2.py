class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack=[]
        operations={'+','-','*','/'}

        for s in tokens:
            if s in operations:
                n2=stack.pop()
                n1=stack.pop()   
                if s=='+':
                    n3=n1+n2
                elif s=='-':
                    n3=n1-n2
                elif s=='*':
                    n3=n1*n2
                elif s=='/':
                    n3=int(n1/n2)
                stack.append(n3)
            else:
                stack.append(int(s))
        return stack[0]
            