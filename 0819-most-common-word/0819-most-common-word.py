
import re
class Solution:
    def mostCommonWord(self, paragraph: str, banned: list[str]) -> str:
        para = re.findall(r'\w+', paragraph.lower())
        d = {}
        for i in para:
            if i not in banned and i in d:
                d[i] += 1
            elif i not in banned and i not in d:
                d[i] = 1

        max_v = 0
        ans = ""
        for n, v in d.items():
            if v > max_v:
                max_v = v
                ans = n

        return ans