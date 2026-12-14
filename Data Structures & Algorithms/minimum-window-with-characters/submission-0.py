class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""
        res = ""
        freq = [0] * 128

        for ch in t:
            freq[ord(ch)] += 1

        left = 0
        count = len(t)
        min_len = float('inf')
        ans = ""

        for right in range(len(s)):

            ch = s[right]

            if freq[ord(ch)] > 0:
                count -= 1

            freq[ord(ch)] -= 1

            while count == 0:

                if right - left + 1 < min_len:
                    min_len = right - left + 1
                    ans = s[left:right+1]

                freq[ord(s[left])] += 1

                if freq[ord(s[left])] > 0:
                    count += 1

                left += 1

        return ans


        


        