class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        d={"(":")","{":"}","[":"]"}
        for i in s:
            if i in {"(","{","["}:
                stack.append(d[i])
            else:
                if stack and i==stack[-1]:
                    stack.pop()
                else:
                    return False
                
        if len(stack)==0:
            return True
        else:
            return False