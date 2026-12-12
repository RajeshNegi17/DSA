class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        M = 10**5
        m1 = m2 = 0  # largest and second-largest absolute values

        for x in nums:
            v = abs(x)
            if v > m1:
                m1, m2 = v, m1
            elif v > m2:
                m2 = v

        return m1 * m2 * M