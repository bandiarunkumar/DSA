class Solution:
    def search(self, nums: list[int], target: int) -> int:
        l, h = 0, len(nums) - 1

        while l <= h:
            mid = (l + h) // 2
            x = nums[mid]

            if x == target:
                return mid
            if x < target:
                l = mid + 1
            else:
                h = mid - 1

        return -1