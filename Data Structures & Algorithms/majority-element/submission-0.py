class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        n = len(nums)
        hashmap = {}
        res, maxcount =0 , 0
        for i in nums:
            hashmap[i] = 1 + hashmap.get(i,0)
            if hashmap[i] > maxcount:
                res = i
                maxcount = max(maxcount,hashmap[i])
        return res
            
            


        