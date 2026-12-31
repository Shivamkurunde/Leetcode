class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
         h = nums[0]
         j = 1
         i = 1
         while j < len(nums):
            if nums[j] > h:
                h = nums[j]
                nums[i],nums[j] = nums[j],nums[i]
                i += 1
                j += 1
                

            else:
                j += 1

            

         return i
            
            
