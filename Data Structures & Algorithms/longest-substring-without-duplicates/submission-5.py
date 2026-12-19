class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        r = 0
        st = set()
        maxc = 0
        while r < len(s):
            if s[r] in st:
                st.remove(s[l])
                l += 1
            else:
                st.add(s[r])
                r += 1
            c = len(st)
            maxc = max(maxc, c)
        return maxc