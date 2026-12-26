class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        res = r

        while l <= r:
            k = (l + r) // 2
            hours = self.eatingRate(k, piles)

            if h >= hours:
                r = k - 1
                res = min(res, k)
            else:
                l = k + 1

        return res

    def eatingRate(self, k, piles):
        hours = 0
        for i in piles:
            hours += math.ceil(i / k)
        return hours