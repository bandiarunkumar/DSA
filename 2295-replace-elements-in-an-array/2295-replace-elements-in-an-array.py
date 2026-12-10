
class Solution:
    def arrayChange(self, nums, operations):
        pos = {v: i for i, v in enumerate(nums)}

        for x, y in operations:
            i = pos.pop(x)
            nums[i] = y
            pos[y] = i

        return nums
