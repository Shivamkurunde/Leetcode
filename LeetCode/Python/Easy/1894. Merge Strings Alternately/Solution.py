class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        s = []
        n, m = len(word1), len(word2)

        for i in range(max(n, m)):
            if i < n:
                s.append(word1[i])
            if i < m:
                s.append(word2[i])

        return ''.join(s)