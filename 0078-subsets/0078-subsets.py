class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        self.result = []
        self.current = []

        def backtracking(index):
            if index == len(nums):
                self.result.append(self.current.copy())
                return

            # Choice 1: Include the element
            self.current.append(nums[index])
            backtracking(index + 1)

            # Undo the choice
            self.current.pop()

            # Choice 2: Exclude the element
            backtracking(index + 1)

        backtracking(0)
        return self.result

        