class Solution:

    def encode(self, strs: List[str]) -> str:
        s = []
        for i in strs:
            l = str(len(i)) + '#' + i
            s.append(l)
        return "".join(s)
    def decode(self, s: str) -> List[str]:
        i = 0
        j = 0
        strs = []
        while i < len(s):
            while s[j] != '#':
                j += 1
            n = int(s[i:j])
            i = j + 1
            j += n
            strs.append(s[i:j + 1])
            i = j + 1
            j = i
        return strs