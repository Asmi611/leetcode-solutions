class Solution:
    def majorityFrequencyGroup(self, s: str) -> str:
        d = {}
        for i in s:
            if i not in d:
                d[i] = 1
            else:
                d[i] += 1
        groups = {}
        for ch in d:
            f = d[ch]
            if f not in groups:
                groups[f] = []
            groups[f].append(ch)
        ans = ""
        max_freq = 0
        for f in groups:
            if (len(groups[f]) > len(ans) or
                (len(groups[f]) == len(ans) and f > max_freq)):
                ans = "".join(groups[f])
                max_freq = f
        return ans
