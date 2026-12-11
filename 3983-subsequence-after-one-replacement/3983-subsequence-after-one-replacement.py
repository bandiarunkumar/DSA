class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        if n > m:
            return False

        left = [m] * (n + 1)
        left[0] = -1

        i = 0
        for j, ch in enumerate(t):
            if i < n and s[i] == ch:
                i += 1
                left[i] = j

        if i == n:
            return True

        right = [-1] * (n + 1)
        right[n] = m

        j = n - 1
        for p in range(m - 1, -1, -1):
            if j >= 0 and s[j] == t[p]:
                right[j] = p
                j -= 1

        for k in range(n):
            if left[k] != m and right[k + 1] != -1:
                if left[k] + 1 < right[k + 1]:
                    return True

        return False