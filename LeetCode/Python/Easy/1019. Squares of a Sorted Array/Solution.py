class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        i = 0
        j = len(nums)-1
        
        L = [0]*len(nums)
        k = len(nums)-1

        while i <= j:
            if nums[i]*nums[i] == nums[j]*nums[j]:
                L[k] = nums[j]*nums[j]
                k -= 1
                j -= 1

            elif nums[i]*nums[i] > nums[j]*nums[j]:
                    L[k] = nums[i]*nums[i]
                    k -= 1
                    i += 1
            else:
                    L[k] = nums[j]*nums[j]
                    k -= 1
                    j -= 1

        return L





