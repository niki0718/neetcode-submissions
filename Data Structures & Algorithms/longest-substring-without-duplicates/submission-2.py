class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = {}
        l = 0
        max_len = 0
        for r in range(len(s)):
            i = s[r]
            if i in res and res[i] >= l:
                l = res[i] + 1
            res[i] = r
            max_len = max(max_len , r - l + 1)
        return max_len

        