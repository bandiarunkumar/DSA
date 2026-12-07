
class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        a = bytearray(hamsters, 'ascii')
        n = len(a)
        ans = 0

        H, DOT, B = 72, 46, 66

        for i in range(n):
            if a[i] != H:
                continue

            if i > 0 and a[i - 1] == B:
                continue

            if i + 1 < n and a[i + 1] == DOT:
                a[i + 1] = B
                ans += 1
            elif i > 0 and a[i - 1] == DOT:
                a[i - 1] = B
                ans += 1
            else:
                return -1

        return ans
