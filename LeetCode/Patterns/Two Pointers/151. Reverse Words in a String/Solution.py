class Solution:
    def reverseWords(self, s: str) -> str:
        L = s.split()
        i = 0
        j = len(L)-1
        while i < j:
            L[i],L[j] = L[j],L[i]
            i += 1
            j -= 1

        return " ".join(L)