class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {}
        for s in strs:
            count = [0]*26
            for c in s:
                count[ord(c)-ord('a')] += 1
            k = tuple(count)
            if k not in d.keys():
                d[k] = []
            d[k].append(s)
        return list(d.values())