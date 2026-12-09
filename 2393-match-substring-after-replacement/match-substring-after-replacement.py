
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:

        mp = set()

        for a, b in mappings:
            mp.add((a, b))

        n = len(s)
        m = len(sub)

        for i in range(n - m + 1):
            match = True

            for j in range(m):
                if sub[j] != s[i + j] and (sub[j], s[i + j]) not in mp:
                    match = False
                    break

            if match:
                return True

        return False
