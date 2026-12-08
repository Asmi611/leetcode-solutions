class Solution:
    def isPalindrome(self, s: str) -> bool:
        str=""
        s=s.lower()
        for i in range(len(s)):
            if s[i].isalnum():
                str+=s[i]
        for i in range(len(str)//2):
            if str[i]!=str[len(str)-1-i]:
                return False
        return True