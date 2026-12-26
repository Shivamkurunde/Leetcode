class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        L = [0]*(len(word1)+len(word2))
        i = 0
        m = 0
        while m < len(word1):
            if i % 2 == 0 or m > len(word2):
                L[i] = word1[m]
                m += 1
            i += 1

        j = 1
        k = 0
        while k < len(word2):
            if L[j] == 0:
               L[j] = word2[k]
               k += 1
               
            j += 1


        return "".join(L[:len(L)])
