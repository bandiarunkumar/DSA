
class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = 0
        last_bucket = -2

        for i in range(n):
            if hamsters[i] != 'H':
                continue

            # Already has a bucket on the left
            if last_bucket == i - 1:
                continue

            # Prefer placing a bucket on the right
            if i + 1 < n and hamsters[i + 1] == '.':
                last_bucket = i + 1
                buckets += 1

            # Otherwise, place it on the left
            elif i > 0 and hamsters[i - 1] == '.':
                last_bucket = i - 1
                buckets += 1

            else:
                return -1

        return buckets
