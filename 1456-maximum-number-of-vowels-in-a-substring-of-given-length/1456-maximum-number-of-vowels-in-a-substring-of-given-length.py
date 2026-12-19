class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels="aeiou"
        sub=s[:k]
        count=0
        for i in range(k):
            if sub[i] in vowels:
                count+=1
        current_count=count
        for i in range(k,len(s)):
            if s[i-k] in vowels:
                current_count-=1
            if s[i] in vowels:
                current_count+=1
            count=max(count,current_count)

        return count
        