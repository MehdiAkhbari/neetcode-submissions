
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        l, r = 1, len(piles) * (1 + (max(piles) // h))


        while  l <= r:
            mid = (l + r) // 2
            print(l , mid, r)


            if self.hours(piles, mid) > h:
                l = mid + 1
            elif self.hours(piles, mid) <= h:
                res = mid
                r = mid - 1
            


        return res

    def hours(self, piles, r):
        res = 0
        for x in piles:
            res += - int(-x // r)

        return res