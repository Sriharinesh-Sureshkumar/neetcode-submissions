class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if nums == []:
            return 0
        s = set(nums)
        maxc = 1
        for n in nums:
            if n - 1 not in s:
                c = 1
                n += 1
                while n in s:
                    c += 1 
                    n += 1
                maxc = max(maxc, c)
        return maxc