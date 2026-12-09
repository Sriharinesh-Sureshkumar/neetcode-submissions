from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = Counter(nums)
        l = [[] for _ in range(len(nums) + 1)]
        for i in freq:
            l[freq[i]].append(i)
        ans = []
        for i in l[::-1]:
            ans.extend(i)
            if len(ans) >= k:
                return ans[:k]
        return ans