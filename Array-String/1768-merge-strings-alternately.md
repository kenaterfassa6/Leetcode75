# 1768. Merge Strings Alternately — Easy — Array / String

---

## Accepted Code

```python
class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        result = ""
        for i in range(len(word1)):
            result += word1[i]
            if i<len(word2):
                result += word2[i]

        if len(word2)>len(word1):
            len1 = len(word1)
            result += word2[len1:]
        return result
```

<img width="1906" height="912" alt="image" src="https://github.com/user-attachments/assets/84a52bf2-ea33-4b8c-af60-092a6cba1f81" />

---

## 1. Problem in my own words

Given two words word1 and word2 return a result that combines them alternatively letter by letter.

---

## 2. Key idea / pattern

I had to iterate through word 1 and word 2 with the same loop so that I can store the iterations alternatively on a new empty string.

---

## 3. Step-by-step approach

1. Create a new empty string that stores the result.
2. Iterate through word1 and word2 but with the range of len(word1)
3. Store every iteration of word1 into the result.
4. Store iterations of word2 if the iteration index is less than word2 into the result.
5. For the condition where len(word2)>len(word1) store word2 where the starting index is len(word1) and the ending index is the end of the string word2 into the result.
6. Return result

---

## 4. Walkthrough

word1=”abc” word2=”pqr”

<img width="975" height="244" alt="image" src="https://github.com/user-attachments/assets/8ecd0646-c274-4545-89bc-a0443cbbbbc4" />

---

## 5. Complexity

The Time Complexity becomes O(n2) since I am concatenating multiple times inside the loop. Even though there is a single loop, concatenation is two times which takes more time than the average O(n) complexity. The Space Complexity becomes O(a+b) where a is the length of word1 and b is the length of word2.

---

## 6. Edge cases

The edge cases are when both strings are empty, either string is empty, both strings have equal lengths, and either the first or second string is longer than the other. I passed them by alternating characters when possible and appending any remaining characters from the longer string. I also handled empty strings by the loop and length check.

---

## 7. Attempts and mistakes

My first attempt for when len(word2)>len(word1) didn’t work for all cases and failed when I submitted because rather than using len(word1) as the starting index I used the difference between the two lengths which made it fail.
