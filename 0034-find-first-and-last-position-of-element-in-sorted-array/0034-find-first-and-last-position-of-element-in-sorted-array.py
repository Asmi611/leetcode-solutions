
class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:

        def binarySearch(leftmost):
            low, high = 0, len(nums) - 1
            ans = -1

            while low <= high:
                mid = (low + high) // 2

                if nums[mid] == target:
                    ans = mid

                    if leftmost:
                        high = mid - 1
                    else:
                        low = mid + 1

                elif nums[mid] < target:
                    low = mid + 1

                else:
                    high = mid - 1

            return ans

        first = binarySearch(True)
        last = binarySearch(False)

        return [first, last]
