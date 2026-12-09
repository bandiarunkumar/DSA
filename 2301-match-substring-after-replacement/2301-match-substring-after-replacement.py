
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        allowed = [set() for _ in range(128)]

        for i in range(128):
            allowed[i].add(chr(i))

        for a, b in mappings:
            allowed[ord(a)].add(b)

        m = len(sub)

        for i in range(len(s) - m + 1):
            for j, c in enumerate(sub):
                if s[i + j] not in allowed[ord(c)]:
                    break
            else:
                return True

        return False
