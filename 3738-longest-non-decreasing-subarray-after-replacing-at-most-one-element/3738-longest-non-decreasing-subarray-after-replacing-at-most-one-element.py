
class Solution:
    def longestSubarray(self, nums):
        n = len(nums)
        left = [1] * n
        ans = 1

        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

            if left[i] > ans:
                ans = left[i]

        right = 0

        for i in range(n - 1, -1, -1):
            l = left[i - 1] if i > 0 else 0

            if l + 1 > ans:
                ans = l + 1

            if right + 1 > ans:
                ans = right + 1

            if 0 < i < n - 1 and nums[i - 1] <= nums[i + 1]:
                curr = l + right + 1

                if curr > ans:
                    ans = curr

            if i < n - 1 and nums[i] <= nums[i + 1]:
                right += 1
            else:
                right = 1

        return ans
