class Solution:
    def mySqrt(self, x: int) -> int:
        l,r = 1, x // 2
        if x == 0:
            return 0
        while l < r:
            m = (l + r + 1) // 2

            if m * m > x:
                # too big
                r = m - 1
            else:
                # potential candidate
                l = m
        
        return l