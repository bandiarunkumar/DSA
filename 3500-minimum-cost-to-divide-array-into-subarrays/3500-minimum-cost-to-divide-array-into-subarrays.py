
class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        total = sum(cost)

        m = [0]
        b = [-k * total]
        head = 0

        pn = pc = ans = 0

        for i in range(n):
            pn += nums[i]
            pc += cost[i]
            x = pn + k

            while head + 1 < len(m):
                if m[head] * x + b[head] <= m[head + 1] * x + b[head + 1]:
                    break
                head += 1

            ans = pn * pc + k * total + m[head] * x + b[head]

            nm = -pc
            nb = ans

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

        return ans + k * total
