class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        m = len(nums)-1
        L = [0]*len(nums)
        
        i = 0
        j = len(nums)-1
        while i <= j:
            if i == j:
                L[m] = nums[i]**2
                i += 1

            elif nums[i]**2 > nums[j]**2:
                 L[m] = nums[i]**2
                 i += 1

            else:
                 L[m] = nums[j]**2
                 j -= 1

            m -= 1


        return L

            



