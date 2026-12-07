from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        freq = defaultdict(list)
        for s in strs:
            t = [0] * 26
            for i in s:
                t[ord(i) - ord('a')] += 1
            x = '#'.join(str(t))
            freq[x].append(s)
        ans = []
        for i in freq:
            ans.append(freq[i])
        return ans        