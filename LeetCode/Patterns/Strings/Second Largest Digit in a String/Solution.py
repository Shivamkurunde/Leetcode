class Solution:
    def secondHighest(self, s: str) -> int:
        h = -1
        sh = -1
        for x in s:
            if ord(x) >= 48 and ord(x) <= 58:
                if int(x) > h:
                    sh = h
                    h = int(x)
                elif int(x)> sh:
                    sh = int(x)
            
        if h > sh:
            return sh
        
        return -1
