class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        d = [nums[i + 1] - nums[i] for i in range(n - 1)]

        left = [1] * (n - 1)
        right = [1] * (n - 1)

        for i in range(1, n - 1):
            if d[i] == d[i - 1]:
                left[i] = left[i - 1] + 1

        for i in range(n - 3, -1, -1):
            if d[i] == d[i + 1]:
                right[i] = right[i + 1] + 1

        ans = max(left) + 1
        ans = max(ans, right[1] + 2, left[-2] + 2)

        for i in range(1, n - 1):
            l = left[i - 2] if i >= 2 else 0
            r = right[i + 1] if i + 1 < n - 1 else 0

            ans = max(ans, l + 2, r + 2)

            diff = nums[i + 1] - nums[i - 1]

            if l and diff == 2 * d[i - 2]:
                ans = max(ans, l + 3)

            if r and diff == 2 * d[i + 1]:
                ans = max(ans, r + 3)

            if not l and not r and diff % 2 == 0:
                ans = max(ans, 3)

            if l and r and d[i - 2] == d[i + 1] and diff == 2 * d[i - 2]:
                ans = max(ans, l + r + 3)

        return min(ans, n)
