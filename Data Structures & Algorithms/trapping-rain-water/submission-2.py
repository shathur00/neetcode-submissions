class Solution:
    def trap(self, height: List[int]) -> int:
        prefix = []
        p_max = 0
        suffix = []
        s_max = 0
        n = len(height)
        for i in range(n):
            if height[i]>p_max:
                p_max = height[i]
            prefix.append(p_max)
        for i in range(n-1,-1,-1):
            if height[i]>s_max:
                s_max = height[i]
            suffix.append(s_max)
        suffix = suffix[::-1]
        vol = 0 
        for i in range(n):
            vol += min(prefix[i],suffix[i]) - height[i]
        return vol