class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        d = {}
        for x in nums1[:m]:
            d[x] = d.get(x,0)+1

        for x in nums2[:n]:
            d[x] = d.get(x,0)+1
            
        idx = 0
        for key in sorted(d.keys()):
            t = d[key]
            while t != 0:
                nums1[idx] = key
                t -= 1
                idx += 1
            
        