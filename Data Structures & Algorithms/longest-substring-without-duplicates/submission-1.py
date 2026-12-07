class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = []
        max_len = 0
        for i in s:
            if i in res:
                index = res.index(i)
                res = res[index+1:]
            res.append(i)
            max_len = max(max_len , len(res))
        return max_len

        