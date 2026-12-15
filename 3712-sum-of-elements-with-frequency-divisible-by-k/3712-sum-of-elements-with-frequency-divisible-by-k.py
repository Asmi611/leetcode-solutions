class Solution:
    def sumDivisibleByK(self, nums: List[int], k: int) -> int:
        freq = [0] * 101
        totalsum = 0

        for num in nums:
            freq[num] += 1

        for i in range(101):
            if freq[i] % k == 0 and freq[i] > 0:
                totalsum += i * freq[i]

        return totalsum