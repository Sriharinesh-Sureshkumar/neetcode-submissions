from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        freq = defaultdict(list)
        for s in strs:
            t = [0] * 26
            for i in s:
                t[ord(i) - ord('a')] += 1
            freq[tuple(t)].append(s)
        return list(freq.values())      