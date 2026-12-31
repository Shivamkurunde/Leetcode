class Solution:
    def reverseOnlyLetters(self, s: str) -> str:
        L = list(s)
        i = 0
        j = len(s)-1
        
        while i < j:
            c = L[i]
            d = L[j]

            if not ( 'A' <= c <= 'Z' or 'a' <= c <= 'z' ):
                i += 1

            elif not ( 'A' <= d <= 'Z' or 'a' <= d <= 'z' ):
                j -= 1

            else:
                L[i],L[j] = L[j],L[i]
                i += 1
                j -= 1


        return "".join(L)

            

            

            


             
        