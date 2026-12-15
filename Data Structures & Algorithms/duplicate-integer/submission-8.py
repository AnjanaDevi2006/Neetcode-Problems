class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        n=len(nums)-1
        n1=set(nums)
        if len(nums)==len(n1):
            return False
        else:
            return True

        
                
                    