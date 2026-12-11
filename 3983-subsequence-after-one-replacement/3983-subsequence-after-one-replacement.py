class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        if n > m:
            return False

        left = [-1] * (n + 1)
        j = 0

        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1

            if j == m:
                break

            left[i + 1] = j
            j += 1

        if left[n] != -1:
            return True

        q = m

        for i in range(n - 1, -1, -1):

            end = left[i]

            if (i == 0 or end != -1) and q - end >= 2:
                return True

            
            p = q - 1

            while p >= 0 and t[p] != s[i]:
                p -= 1

            if p < 0:
                break

            q = p

        return False