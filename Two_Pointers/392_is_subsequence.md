# 392. Is Subsequence — Easy — Two Pointers

```python
class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        current = 0

        for i in range(len(t)):
            if current < len(s) and t[i] == s[current]:
                current += 1

        if current == len(s):
            return True
        else:
            return False
```
<img width="1896" height="910" alt="image" src="https://github.com/user-attachments/assets/d9e2f675-3355-4937-9c18-b37bede30978" />

**1. Problem in my own words:**

Given two strings s and t, determine whether s is a subsequence of t.

**2. Key idea / pattern:**

I used two pointers approach, one pointer sliding through s and the other iterating through t. Then checked whether the current character in the iteration matches the current character in the subsequence.

**3. Step-by-step approach:**

a. Set current to 0.

b. Use for loop to iterate through t with range.

c. Check whether the current is less than the length of the subsequence s and whether the current character in the iteration matches the current character in the subsequence.

d. If that’s true increment current by one.

e. After exiting the loop, check whether current is equal to the length of s and return True if it is. Otherwise, return False.

**4. Walkthrough:**

Let s = "abc" and t = "ahbgdc". Initially, current = 0. For each of t's characters, we check if it is equal to s[current]. In t[0] we see "a" which is equal to s[0]. Therefore current is updated to 1. We continue to do this and eventually locate "b" (t[2]) and "c" (t[5]). Every time there is a match we increase current. Finally, current is 3. Since this is the same as the length of s, we output True.

**5. Complexity:**

The time complexity is O(n) as it only used one loop to go through t to evaluate the answer. The space complexity is O(1) because we just used variables.

**6. Edge cases:**

An empty s, an empty t, both strings being empty, s being longer than t and repeated characters in s.

**7. Attempts and mistakes:**

I first looked at each individual character within t and compared these to those in s, appending common characters to another string. However, this did not allow me to check the correct order of duplicate characters successfully. So, I introduced a variable (current) which indicated which character from s I was looking for. This allowed me to apply a two-pointer method effectively.
