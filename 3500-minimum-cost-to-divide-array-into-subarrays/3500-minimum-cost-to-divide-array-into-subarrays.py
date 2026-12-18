
class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        p = [0] * (n + 1)
        c = [0] * (n + 1)

        for i in range(n):
            p[i + 1] = p[i] + nums[i]
            c[i + 1] = c[i] + cost[i]

        total = c[n]
        q = [(0, -k * total)]
        head = 0
        dp = [0] * (n + 1)

        def value(line, x):
            return line[0] * x + line[1]

        for i in range(1, n + 1):
            x = p[i] + k

            while head + 1 < len(q) and value(q[head], x) >= value(q[head + 1], x):
                head += 1

            dp[i] = p[i] * c[i] + k * total + value(q[head], x)

            new = (-c[i], dp[i])

            while len(q) - head >= 2:
                m1, b1 = q[-2]
                m2, b2 = q[-1]
                m3, b3 = new

                if (b2 - b1) * (m2 - m3) >= (b3 - b2) * (m1 - m2):
                    q.pop()
                else:
                    break

            q.append(new)

        return dp[n] + k * total
