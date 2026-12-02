# 605. Can Place Flowers — Easy — Array / String

```python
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
```

<img width="1882" height="919" alt="image" src="https://github.com/user-attachments/assets/a84898c1-3ab9-49a2-bc2b-3876de7fabd5" />


## 1. Problem in my own words

The problem requires us to identify whether we can plant a flower in a flowerbed given the condition that 2 adjacent flowers can’t be planted.

## 2. Key idea / pattern

After analyzing the flowerbed to identify if a particular location and its neighbouring locations are currently empty, a flower is inserted there and n is decreased. This is continued either for all elements within the array.

## 3. Step-by-step approach

a) Check for a flowerbed array that only has one element using an if condition and decrease n by 1.

b) Return True if n is less than or equal to zero.

c) Iterate through the flowerbed array using an index.

d) If n equals 0 then return True.’

e) If the flowerbed[i] is the first within the array then check if flowerbed[i] and flowerbed[i+1] are both available.

f) If the flowerbed[i] is the last within the array then check if flowerbed[i] and flowerbed[i-1] are both available.

g) For all other locations analyse if itself, and both neighbouring locations are all available.

h) If this is true then insert a flower (changing this location to a 1) and again decrease n by 1.

i) Return True if n is less than or equal to 0.

## 4. Walkthrough

For flowerbed [1, 0, 0, 0, 1], and n = 1, we can’t plant the flower in the first spot since it’s already occupied. We can’t also plant the flower in the second spot because we can’t plant adjacent flowers. A flower can be planted on the third spot because the left and the right spots aren’t occupied. Since we just needed a spot for 1 flower our program returns True.

## 5. Complexity

The Time complexity is O(n) since the program iterates n times. The Space complexity is O(1) since we didn’t use additional data structure to store the result. We just modified the existing one.

## 6. Edge cases

In some cases, there may only be one available location within a flowerbed. Where one of the first or last locations is available and has one neighbouring available location, a flower can be inserted here. Assuming that enough appropriate locations exist for insertion then True will be returned. However, if not, then False is returned. Furthermore, if n is already 0 then True should be returned and no further analysis should occur.

## 7. Attempts and mistakes

I had issues in accessing neighbouring items in my list. I would attempt to access flowerbed[i+1] and then get an IndexError as I was already at the final item. To overcome this, I added further if and elif statements.
