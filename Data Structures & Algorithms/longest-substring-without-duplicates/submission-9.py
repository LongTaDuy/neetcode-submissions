class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        l, r = 0, 0
        freq = {}
        while r < len(s):
            if s[r] in freq:
                l = max(l, freq[s[r]] + 1)
            freq[s[r]] = r
            res = max(res, r - l + 1)
            r += 1
        return res