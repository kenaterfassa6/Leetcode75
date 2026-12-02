class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        if len(flowerbed) == 1:
            if flowerbed[0] == 0:
                n -= 1
            if n<=0:
               return True
            else:
               return False

        for i in range(len(flowerbed)):
            if n == 0:
                return True

            if i == 0 and flowerbed[i] == flowerbed[i+1] == 0:
                n -= 1
                flowerbed[i] = 1

            elif i == len(flowerbed)-1 and flowerbed[i] == flowerbed[i-1] == 0:
                n -= 1
                flowerbed[i] = 1

            elif i > 0 and i < len(flowerbed)-1 and flowerbed[i] == 0 and flowerbed[i-1] == flowerbed[i+1] == 0:
                n -= 1
                flowerbed[i] = 1

        if n==0:
            return True
        else:
            return False
