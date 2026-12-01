class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n = len(nums)
        seen = {}
        for i in range(n):
            rest = target - nums[i]
            
            if rest in seen:
                return [seen[rest], i]

            seen[nums[i]] = i


        