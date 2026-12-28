class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        result = []
        current = []
        def backtracking(start):
            if len(current) == k:
                result.append(current.copy())
                return
            for i in range(start, n + 1):
                # Choose
                current.append(i)

                # Explore
                backtracking(i + 1)

                # Undo
                current.pop()
        backtracking(1)
        return result