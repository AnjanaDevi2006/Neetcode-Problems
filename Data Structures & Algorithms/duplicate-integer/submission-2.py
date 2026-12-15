class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        n=len(nums)-1
        n1=set(nums)
        if len(nums)==len(n1):
            return False
        else:
            return True

        hashset=set()
        for i in nums:
            if i in hashset:
                return True
            hashset.add(i)
        return False
                
                    