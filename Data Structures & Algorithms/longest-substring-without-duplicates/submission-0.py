from collections import defaultdict
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        d = set()
        r,l=0,0
        n = len(s)
        m = 0
        while(r<n and l<n):
            if s[r] not in d:
               d.add(s[r])
               m = max(m,r-l+1)
               r+=1
            else:
                d.remove(s[l])
                l+=1
        return m
            