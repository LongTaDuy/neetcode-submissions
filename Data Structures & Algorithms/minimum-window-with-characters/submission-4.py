class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "":
            return ""
        window, countT = {}, {}
        for i in t:
            if i in countT:
                countT[i] += 1
            else:
                countT[i] = 1
        need, have = len(countT), 0
        min_count = float("inf")
        l, r = 0, 0
        res = [-1, -1]
        while r < len(s):
            if s[r] in window:
                window[s[r]] += 1
            else:
                window[s[r]] = 1
            if s[r] in countT and window[s[r]] == countT[s[r]]:
                have += 1
            while need == have:
                if r - l + 1 < min_count:
                    min_count = r - l + 1
                    res = [l, r]
                if s[l] in countT and window[s[l]] == countT[s[l]]:
                    have -= 1
                window[s[l]] -= 1
                l += 1
            r += 1
        l, r = res
        return s[l : r + 1] if min_count != float("inf") else ""