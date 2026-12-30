class Solution:
    def getLeastFrequentDigit(self, n: int) -> int:
        d = {}
        for i in str(n):
            if i in d:
                d[i] += 1
            else:
                d[i] = 1
        min_cal = float("inf")
        for i, v in d.items():
            if min_cal > v:
                min_cal = v

        ans = float("inf")
        for i, v in d.items():
            if min_cal == v:
                ans = min(ans, int(i))

        return ans