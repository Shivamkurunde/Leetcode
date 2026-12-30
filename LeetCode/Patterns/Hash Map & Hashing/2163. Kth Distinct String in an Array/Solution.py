class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        d = {}
        first = ""
        
        for ch in arr:
            d[ch] = d.get(ch,0)+1

        for ch in arr:
            if d[ch] == 1:
                k -= 1
                if k == 0:
                   return ch
                
     
        return ""