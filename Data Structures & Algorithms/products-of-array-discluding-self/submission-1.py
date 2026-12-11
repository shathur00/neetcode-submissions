import copy
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        index = []
        prod = 1
        flag = False
        for i in range(len(nums)):
            if nums[i] == 0:
                index.append(i)
                flag = True
            else:
                prod*=nums[i]
        if flag:
            res = [0]*len(nums)
            if(len(index)>1):
                return res
            for i in index:
                res[i]=prod
            return res
        else:
            res = copy.deepcopy(nums)
            for i in range(len(res)):
                res[i] = int(prod/res[i])
            return res
            