class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        if len(nums) == 0:
            return 0
      
        i = 0
        j = 0
        while j < len(nums) and i < len(nums):
                    
            if nums[i] == val:
                if nums[j] != val:
                    nums[i],nums[j] = nums[j],nums[i]
                    i += 1
                    j += 1
                else:
                    j += 1
                
            else:
                i += 1  
                j += 1
        return i