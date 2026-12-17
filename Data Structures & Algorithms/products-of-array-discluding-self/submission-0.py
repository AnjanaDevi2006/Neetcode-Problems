class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n=len(nums)
        answer= [0]*n
        answer[0]=1
        for i in range(1,n):
            answer[i]=answer[i-1]*nums[i-1]
        rightprod = 1
        for i in range(n-1,-1,-1):
            answer[i] *= rightprod
            rightprod *= nums[i]
        return answer