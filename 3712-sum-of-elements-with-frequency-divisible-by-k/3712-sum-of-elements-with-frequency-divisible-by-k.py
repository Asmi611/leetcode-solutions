class Solution:
    def sumDivisibleByK(self, nums: List[int], k: int) -> int:
        freq = {}
        totalsum = 0

        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        for num, count in freq.items():
            if count % k == 0:
                totalsum += num * count

        return totalsum