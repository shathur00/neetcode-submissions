class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sol = []
        for i in range(0,len(nums)):
            req = target - nums[i]
            if(req in nums and i!=nums.index(req)):
                sol += [i,nums.index(req)]
                break
        sol.sort()
        return sol
            