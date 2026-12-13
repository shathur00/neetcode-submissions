class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        for i in range(len(nums)):
            if( nums[i] > 0):
                break
            #if( nums[i] == nums[i+1] and nums[i]<0):
            #   continue
            low,high = i+1,len(nums)-1

            while( low < high ):
                s = nums[i]+nums[low]+nums[high]
                if s == 0:
                    if([nums[i],nums[low],nums[high]] not in res):
                        res.append([nums[i],nums[low],nums[high]])
                    low , high = low+1, high-1
                    while(low<high and nums[low]==nums[low-1]):
                        low+=1
                    while(low<high and nums[high]==nums[high+1]):
                        high-=1
                elif s<0:
                    low+=1
                elif s>0:
                    high-=1

        return res