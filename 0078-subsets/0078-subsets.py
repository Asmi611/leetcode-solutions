class Solution:
    def subsets(self, nums):
        res, path = [], []
        def dfs(start):
            res.append(path[:]) # every node is a subset
            for i in range(start, len(nums)):
                path.append(nums[i]) # choose
                dfs(i + 1) # only later elements
                path.pop() # undo
        dfs(0)
        return res