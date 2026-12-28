class Solution:
    def flipAndInvertImage(self, image: list[list[int]]) -> list[list[int]]:
        for i in range(len(image)):
            j = 0
            k = len(image[i])-1
            while j <= k:

                if j == k:
                     if image[i][j] == 0:
                        image[i][j] = 1
                     else:
                        image[i][j] = 0
                
                else:

             
                    image[i][j],image[i][k] = image[i][k],image[i][j] 

                    if image[i][j] == 0:
                       image[i][j] = 1
                    else:
                        image[i][j] = 0
                    
                    if image[i][k] == 0:
                       image[i][k] = 1
                    else:
                        image[i][k] = 0

                j += 1
                k -= 1s

        return image
