class Solution:
    def countBits(self, n: int) -> List[int]:
        res = []
        for i in range(n+1):
            check = str(bin(i))
            res.append(check.count('1'))
        return res