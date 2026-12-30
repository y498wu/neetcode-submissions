class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        dlen = len(digits)
        res = 0
        for i, digit in enumerate(digits):
            res += (10 ** (dlen - i - 1)) * digit
        return [int(i) for i in str(res+1)]