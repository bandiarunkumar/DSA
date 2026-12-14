
class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def count(g):
            dp = [0] * n
            ans = 0

            for i in range(m):
                prev = dp[:]

                for j in range(n):
                    if g[i][j]:
                        if i > 0 and 0 < j < n - 1:
                            dp[j] = 1 + min(
                                prev[j - 1],
                                prev[j],
                                prev[j + 1]
                            )
                        else:
                            dp[j] = 1
                        ans += dp[j] - 1
                    else:
                        dp[j] = 0

            return ans

        return count(grid) + count(grid[::-1])
