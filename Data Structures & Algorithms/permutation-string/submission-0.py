class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        res = [0] * 26
        for ch in s1:
            index = ord(ch) - ord('a')
            res[index] += 1
        for ch in range(len(s1)):
            index = ord(s2[ch]) - ord('a')
            res[index] -= 1

        if all(x == 0 for x in res):
            return True
        for i in range(len(s1) , len(s2)):
            new_index = ord(s2[i]) - ord('a')
            old_index = ord(s2[i -len(s1)]) - ord('a')
            res[new_index] -= 1
            res[old_index] += 1
            if all(x == 0 for x in res):
                return True
        return False


                 
            
        