
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        can = [[False] * 128 for _ in range(128)]

        for i in range(128):
            can[i][i] = True

        for a, b in mappings:
            can[ord(a)][ord(b)] = True

        n, m = len(s), len(sub)

        for i in range(n - m + 1):
            for j in range(m):
                if not can[ord(sub[j])][ord(s[i + j])]:
                    break
            else:
                return True

        return False
