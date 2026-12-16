
class Solution:
    def longestSubarray(self, nums):
        n = len(nums)
        left = [1] * n

        prev = nums[0]
        for i in range(1, n):
            curr = nums[i]
            if curr >= prev:
                left[i] = left[i - 1] + 1
            prev = curr

        ans = max(left)
        right = 1

        for i in range(n - 1, -1, -1):
            l = left[i - 1] if i else 0

            if l + 1 > ans:
                ans = l + 1

            if right + 1 > ans:
                ans = right + 1

            if 0 < i < n - 1 and nums[i - 1] <= nums[i + 1]:
                val = l + right + 1
                if val > ans:
                    ans = val

            if i < n - 1 and nums[i] <= nums[i + 1]:
                right += 1
            else:
                right = 1

        return min(ans, n)
