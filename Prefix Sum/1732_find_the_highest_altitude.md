
# 1732. Find the Highest Altitude — Easy — Prefix Sum

```python
class Solution:
    def largestAltitude(self, gain: list[int]) -> int:

        totalsum = [0] * (len(gain) + 1)

        for i in range(1, len(totalsum)):
            totalsum[i] = gain[i-1] + totalsum[i-1]

        return max(totalsum)
```

<img width="1902" height="894" alt="image" src="https://github.com/user-attachments/assets/6abcf914-1267-406c-b4d7-e8ac6a9ef765" />


## 1. Problem in my own words:

Given a list of numbers find the highest altitude that can be reached after going through the ups and lows.

## 2. Key idea / pattern:

I used the prefix sum approach where I stored the sum in a list total sum. Then I evaluated the maximum out of the total sum list to find the highest altitude.

## 3. Step-by-step approach:

a. Set the total sum into a list containing zeros that are len(gain)+1 in number. This is done to avoid edge case problems where the index becomes a negative number.

b. Iterate through the list using a for loop in the range 1 till the len(gain).

c. Set the total sum[i] to the sum of gain[i-1]and the previous total sum.

d. Return the maximum out of the totalsum.

## 4. Walkthrough:

Given `gain = [-5, 1, 5, 0, -7]`, we start at altitude `0`.

| Index | Gain | Calculation | Altitude |
|---|---|---|---|
| Start | - | Starting altitude | 0 |
| 1 | -5 | 0 + (-5) | -5 |
| 2 | 1 | -5 + 1 | -4 |
| 3 | 5 | -4 + 5 | 1 |
| 4 | 0 | 1 + 0 | 1 |
| 5 | -7 | 1 + (-7) | -6 |

## 5. Complexity:

O(n) because we go through the gain array once to calculate the cumulative altitudes. The max() operation also takes O(n), so the overall time complexity remains O(n). The space complexity is O(n) because we create the totalsum array, which stores n + 1 altitude values.

## 6. Edge cases:

The edge cases are an empty gain array, when all gains are negative, when all gains are positive and gains that add up to zero.

## 7. Attempts and mistakes:

My approach uses an extra array to store every prefix sum. I included the starting altitude 0 in the array, which is important because the highest altitude could be the starting point if every gain is negative.
