class Solution:
    def trap(self, height: List[int]) -> int:
        ans = 0
        n = len(height)
        lmax = [0 for i in range(n)]
        rmax = [0 for i in range(n)]
        for i in range(1,n):
            lmax[i] = max(lmax[i-1],height[i-1])
        for i in range(n-2,-1,-1):
            rmax[i] = max(rmax[i+1],height[i+1])
        
        for i in range(1,n):
            if lmax[i] > height[i] < rmax[i]:
                ans+= min(lmax[i],rmax[i]) - height[i]
                
            

        return ans
                
