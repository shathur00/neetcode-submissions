class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        l = 0
        res = 0
        max_freq = 0

        for r in range(len(s)):
            # 1. Expand: add s[r] to the frequency map
            count[s[r]] = count.get(s[r], 0) + 1
            max_freq = max(max_freq, count[s[r]])

            # 2. Shrink: if replacements needed > k, move l forward
            while (r - l + 1) - max_freq > k:
                count[s[l]] -= 1
                l += 1

            # 3. Record: window [l .. r] is valid
            res = max(res, r - l + 1)

        return res