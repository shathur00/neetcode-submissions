from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = defaultdict(int)
        res = []
        for i in nums:
            d[i] += 1
        inv = [[] for _ in range(len(nums)+1)]
        for key,val in d.items():
            inv[val].append(key)
        for i in inv:
            res += i
        res = res[-k:]
        return res  