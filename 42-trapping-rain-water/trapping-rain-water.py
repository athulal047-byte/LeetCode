class Solution:
    def trap(self, height: list[int]) -> int:
        lw =  0
        rw = len(height)-1
        maxl=height[lw]
        maxr=height[rw]
        water = 0

        while lw< rw:
            if maxl < maxr:
                lw = lw +1
                maxl=max(maxl,height[lw])
                water = water+ maxl - height[lw]
            else:
                rw = rw -1
                maxr = max(maxr,height[rw])
                water = water + maxr - height[rw]
        return water