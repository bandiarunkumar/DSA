
class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        p = [0] * (n + 1)
        c = [0] * (n + 1)

        for i in range(n):
            p[i + 1] = p[i] + nums[i]
            c[i + 1] = c[i] + cost[i]

        total = c[n]
        m = [0]
        b = [-k * total]
        head = 0
        dp = [0] * (n + 1)

        for i in range(1, n + 1):
            x = p[i] + k

            while head + 1 < len(m) and m[head] * x + b[head] >= m[head + 1] * x + b[head + 1]:
                head += 1

            dp[i] = p[i] * c[i] + k * total + m[head] * x + b[head]

            nm = -c[i]
            nb = dp[i]

            while len(m) - head >= 2:
                m1, m2 = m[-2], m[-1]
                b1, b2 = b[-2], b[-1]

                if (b2 - b1) * (m2 - nm) >= (nb - b2) * (m1 - m2):
                    m.pop()
                    b.pop()
                else:
                    break

            m.append(nm)
            b.append(nb)

        return dp[n] + k * total
