class Solution:
    def flipAndInvertImage(self, image: list[list[int]]) -> list[list[int]]:
       return [ [x^1 for x in word[::-1]] for word in image ] 
