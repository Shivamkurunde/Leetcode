class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
       if len(s) < 1:
        return True
       
       curr = s[0]
       i = 0
       j = 0
       c = 0

       while j < len(s) and i < len(t):
            if t[i] == curr:
                c += 1
                if j < len(s)-1:
                   j += 1
                curr = s[j]
                
            i += 1


       if c < len(s):
           return False

       return True