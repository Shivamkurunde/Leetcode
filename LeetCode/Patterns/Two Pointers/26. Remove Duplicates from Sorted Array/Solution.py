class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        if len(nums) < 2:
          return len(nums)

        i = 1
        j = 2
        h = nums[0]

        while j < len(nums):
            if nums[j] > h:
                h = nums[j]
                nums[j],nums[i] = nums[i],nums[j]
                i += 1
                j += 1
            else:
                j += 1

                
        return i
            






