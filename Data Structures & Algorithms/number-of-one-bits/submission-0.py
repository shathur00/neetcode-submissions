class Solution:
    def hammingWeight(self, n: int) -> int:
        n = str(bin(n))
        return int( n.count('1') )