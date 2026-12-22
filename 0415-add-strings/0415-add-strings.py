class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        i=len(num1)-1
        j=len(num2)-1
        carry=0
        result=[]
        while j>=0 or i>=0 or carry:
            d1=ord(num1[i])-ord('0') if i>=0 else 0
            d2=ord(num2[j])-ord('0') if j>=0 else 0
            result.append(str((d1+d2+carry)%10))
            carry=(d1+d2+carry)//10
            i-=1
            j-=1
        return "".join(result[::-1])
