class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        
        prefix = [None] * (n + 1)
        prefix[0] = -1

        i = 0
        for p in range(m):
            if i < n and s[i] == t[p]:
                i += 1
                prefix[i] = p

        
        if i == n:
            return True

        
        suffix = [None] * (n + 1)
        suffix[n] = m

        j = n - 1
        for p in range(m - 1, -1, -1):
            if j >= 0 and s[j] == t[p]:
                suffix[j] = p
                j -= 1

        
        for k in range(n):
            if prefix[k] is not None and suffix[k + 1] is not None:
                if prefix[k] + 1 < suffix[k + 1]:
                    return True

        return False