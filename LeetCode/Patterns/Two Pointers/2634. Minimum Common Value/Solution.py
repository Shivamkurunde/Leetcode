class Solution:
    def getCommon(self, nums1: list[int], nums2: list[int]) -> int:
        s1 = set(nums1)
        s2 = set(nums2)

        res = list(s1 & s2)
        if len(res) >= 1:
            res.sort()
            return res[0]

        return -1
    
        