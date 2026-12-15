class Solution:
    def reverseWords(self, s: str) -> str:
        l=s.split()
        for i in range(len(l)//2):
           l[i],l[len(l)-i-1]=l[len(l)-1-i],l[i]
        return " ".join(l)
