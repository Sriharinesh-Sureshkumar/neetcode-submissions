class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        r = 0
        st = set()
        maxc = 0
        while r < len(s):
            while s[r] in st:
                st.remove(s[l])
                l += 1
            st.add(s[r])
            r += 1
            maxc = max(maxc, len(st))
        return maxc