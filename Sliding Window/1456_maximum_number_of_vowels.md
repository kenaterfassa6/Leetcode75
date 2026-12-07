# 1456. Maximum Number of Vowels in a Substring of Given Length — Medium — Sliding Window

```python
class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = "aeiou"
        maxcount = 0
        count = 0

        for i in range(k):
            if s[i] in vowels:
                count += 1

        maxcount = count

        for j in range(1, len(s)-k+1):
            if s[j-1] in vowels:
                count -= 1

            if s[j+k-1] in vowels:
                count += 1

            maxcount = max(count, maxcount)

        return maxcount
```
<img width="1892" height="919" alt="image" src="https://github.com/user-attachments/assets/2b2e3846-e105-47c9-8905-dca8b0366bf0" />

**1. Problem in my own words:** Given a string find the maximum number of vowels that we can find from all the possible substrings that span k number of letters.

**2. Key idea / pattern:** My main approach is sliding window. I first counted the number of vowels found in the first k elements and then assigned it to maxcount. I then assigned a for loop to update the count number as the window slides by one character. In the process of updating the count, I also checked whether the current count window is the maxcount. Finally, my program returns maxcount.

**3. Step-by-step approach:**

a. Create a variable vowels and set it to the string “aeiou”.

b. Set a variable maxcount to 0.

c. Set another variable count to 0.

d. Iterate through k number of characters in the string using a for loop and increment the count as you encounter a vowel.

e. Set maxcount to count.

f. Create another for loop that ranges from one to the length of the string -k+1.

g. If the character leaving the window is a vowel, decrease count by 1.

h. If the character being added to the window is a vowel, increase count by 1.

i. Set the max count to the maximum of maxcount and count.

j. Return maxcount.

**4. Walkthrough:** For string s = "abciiidef" and value for k = 3: initial window: "abc" has one vowel. So count = 1 and maxcount = 1. Shift window right. In window "bci", subtract 1 for a and add 1 for i. Count remains 1. Then in window "cii" subtract 1 for b and add 1 for i. Count becomes 2. Next in window "iii" subtract 1 for c and add 1 for i. Count becomes 3. Shift to window "iid" — subtract 1 for i and add 1 for d. Count reduces to 2. In window "ide" subtract 1 for i and add 1 for e. Count remains 2. Finally in window "def" subtract 1 for i and add 1 for f. Count is reduced to 1. The maximum number of vowels in any window was 3. Therefore, the function returns 3.

**5. Complexity:** The time complexity is O(n) since we used two separate for loops that aren’t nested in each other. The space complexity is O(1) because we only used variables to store information and no advanced data structures like lists.

**6. Edge cases:** The edge cases include when the string contains no vowels, when all characters in the window are vowels, when k is equal to the length of the string, when the maximum number of vowels is in the first window, when the maximum number of vowels is in the last window and when the maximum number of vowels occurs in a middle window.

**7. Attempts and mistakes:** I initially used a brute force approach that involved 2 nested for loops. But I thought the sliding window would be a better approach since it used 2 separate for loops that aren’t nested in each other to get a better time complexity.
