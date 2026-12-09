class Solution:

    def encode(self, strs: List[str]) -> str:
        s = []
        for i in strs:
            l = str(len(i)) + '#' + i
            s.append(l)
        return "".join(s)
    def decode(self, s: str) -> List[str]:
        i = 0
        strs = []
        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            n = int(s[i:j])
            i = j + 1
            j += n + 1
            strs.append(s[i:j])
            i = j
        return strs