class Solution:
    def getSum(self, a: int, b: int) -> int:
        while b:
            carry = (a & b) << 1  # compute carry
            a = a ^ b             # add without carry
            b = carry             # update carry
        return a
