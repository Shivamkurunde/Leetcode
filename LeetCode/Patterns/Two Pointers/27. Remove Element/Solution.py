class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        if len(nums) == 0:
            return 0
       
        i = 0
        j = len(nums)-1

        while i < j:
            if nums[i] == val:
                if nums[j] != val:
                    nums[i],nums[j] = nums[j],nums[i] 
                    i += 1
                    j -= 1
                else:
                    j -= 1
            else:
                i += 1

        if nums[i] == val:
            return i
        return i+1