class Solution:
    def xorQueries(self, arr: list[int], queries: list[list[int]]) -> list[int]:
        prefix = [0]
        for x in arr:
            prefix.append(prefix[-1] ^ x)
        result = []
        for left, right in queries:
            result.append(prefix[right + 1] ^ prefix[left])
        return result