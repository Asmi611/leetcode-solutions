class Solution:
    def isValid(self, word: str) -> bool:
        vowels="aeiou"
        vowel_count=0
        consonant_count=0
        for i in word:
            if not i.isalnum():
                return False
            if i.isalpha():
                if i.lower() in vowels:
                    vowel_count+=1
                else:
                    consonant_count+=1
        if len(word)>=3 and vowel_count>=1 and consonant_count>=1:
            return True

        return False
            