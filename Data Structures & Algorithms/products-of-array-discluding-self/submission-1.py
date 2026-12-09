class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [1 for i in range(n)]
        res1 = [1 for i in range(n)]
        for i in range(1,n):
            res[i] = res[i-1] * nums[i-1]
        for j in range(n-2,-1,-1):
            res1[j] = res1[j+1] * nums[j+1] 
        return [res[i]*res1[i] for i in range(n)]


        