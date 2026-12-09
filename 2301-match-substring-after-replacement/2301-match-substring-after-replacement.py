
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        allowed = [1 << i for i in range(128)]

        for a, b in mappings:
            allowed[ord(a)] |= 1 << ord(b)

        n, m = len(s), len(sub)
        codes = [allowed[ord(c)] for c in sub]
        target = [ord(c) for c in s]

        for i in range(n - m + 1):
            for j in range(m):
                if not (codes[j] >> target[i + j] & 1):
                    break
            else:
                return True

        return False
