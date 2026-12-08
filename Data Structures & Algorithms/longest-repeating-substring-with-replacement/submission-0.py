class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = [0] * 26
        l = 0
        max_len = 0
        max_freq = 0

        for i in range(len(s)):
            ch = s[i]
            index = ord(ch) - ord('A')
            res[index] += 1

            max_freq = max(max_freq, res[index])

            if (i - l + 1) - max_freq > k:
                left_index = ord(s[l]) - ord('A')
                res[left_index] -= 1
                l += 1

            max_len = max(max_len, i - l + 1)

        return max_len




        