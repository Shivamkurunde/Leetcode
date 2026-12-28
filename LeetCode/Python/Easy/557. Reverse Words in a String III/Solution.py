class Solution:
    def reverseWords(self, s: str) -> str:
        L = s.split()
        r = []
        for w in L:
            r.append(w[::-1])
                                  
        return " ".join(r)
        

