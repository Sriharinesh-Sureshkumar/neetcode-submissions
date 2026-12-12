from collections import defaultdict
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        d = defaultdict(int)
        c = 0
        for n in nums:
            if not d[n]:
                d[n] = d[n - 1] + d[n + 1] + 1
                d[n - d[n - 1]] = d[n]
                d[n + d[n + 1]] = d[n]
                c = max(c, d[n])
        return c