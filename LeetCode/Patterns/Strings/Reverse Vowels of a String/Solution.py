class Solution:
    def reverseVowels(self, s: str) -> str:
        L = list(s)
        v = {'a','e','i','o','u'}
        i = 0
        j = len(s)-1
        while i < j:
            if L[i].lower() in v:
                if L[j].lower() in v:
                    L[i],L[j] = L[j],L[i]
                    i += 1
                    j -= 1

                else:
                    j -= 1
            else:
                i += 1

        return "".join(L)