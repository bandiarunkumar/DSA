
class Solution:
    def arrayChange(self, nums, operations):
        mp = {}

        for x, y in operations[::-1]:
            mp[x] = mp.get(y, y)

        for i in range(len(nums)):
            nums[i] = mp.get(nums[i], nums[i])

        return nums
