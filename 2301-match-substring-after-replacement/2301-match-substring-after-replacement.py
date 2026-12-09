
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        n, m = len(s), len(sub)

        if m > n:
            return False

        allowed = [1 << i for i in range(128)]

        for a, b in mappings:
            allowed[ord(a)] |= 1 << ord(b)

        positions = [0] * 128

        for i, c in enumerate(s):
            positions[ord(c)] |= 1 << i

        candidates = (1 << (n - m + 1)) - 1

        for j, c in enumerate(sub):
            mask = 0
            bits = allowed[ord(c)]

            while bits:
                bit = bits & -bits
                mask |= positions[bit.bit_length() - 1]
                bits ^= bit

            candidates &= mask >> j

            if not candidates:
                return False

        return True
